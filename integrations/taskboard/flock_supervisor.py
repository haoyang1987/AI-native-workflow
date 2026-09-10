#!/usr/bin/env python3
"""Run one child while holding an existing, user-owned POSIX flock."""

from __future__ import annotations

import argparse
import errno
import fcntl
import os
import signal
import stat
import subprocess
import sys
from pathlib import Path
from typing import Sequence


def parse_args(argv: Sequence[str]) -> tuple[Path, list[str]]:
    parser = argparse.ArgumentParser(
        description="Run a child while holding an existing POSIX launcher lock.",
    )
    parser.add_argument("lock_path", type=Path)
    try:
        separator = list(argv).index("--")
    except ValueError:
        parser.error("provide an executable after --")
    parsed = parser.parse_args(list(argv[:separator]))
    child = list(argv[separator + 1 :])
    if not child:
        parser.error("provide an executable after --")
    return parsed.lock_path, child


def open_owned_regular_lock(lock_path: Path) -> int:
    """Open exactly the existing lock inode without changing its contents or mode."""
    flags = os.O_RDWR
    nofollow = getattr(os, "O_NOFOLLOW", 0)
    try:
        fd = os.open(lock_path, flags | nofollow)
    except FileNotFoundError as error:
        raise ValueError("launcher lock does not exist") from error
    except OSError as error:
        if error.errno == errno.ELOOP:
            raise ValueError("launcher lock must not be a symlink") from error
        raise

    try:
        metadata = os.fstat(fd)
        if not stat.S_ISREG(metadata.st_mode):
            raise ValueError("launcher lock must be an ordinary file")
        if metadata.st_uid != os.getuid():
            raise ValueError("launcher lock must be owned by the current user")
        return fd
    except BaseException:
        os.close(fd)
        raise


def try_lock(fd: int) -> bool:
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except OSError as error:
        if error.errno in (errno.EACCES, errno.EAGAIN):
            return False
        raise


def exit_status(returncode: int) -> int:
    return 128 + -returncode if returncode < 0 else returncode


def run(lock_path: Path, child_args: Sequence[str]) -> int:
    try:
        lock_fd = open_owned_regular_lock(lock_path)
    except (OSError, ValueError) as error:
        print(f"flock supervisor: {error}", file=sys.stderr)
        return 2

    try:
        if not try_lock(lock_fd):
            print("flock supervisor: launcher lock is busy; child was not started", file=sys.stderr)
            return 3

        child: subprocess.Popen[bytes] | None = None
        forwarded_signal: int | None = None

        def forward(signum: int, _frame: object) -> None:
            nonlocal forwarded_signal
            if forwarded_signal is not None:
                return
            forwarded_signal = signum
            if child is not None and child.poll() is None:
                child.send_signal(signum)

        previous_handlers = {
            signum: signal.signal(signum, forward)
            for signum in (signal.SIGINT, signal.SIGTERM)
        }
        try:
            try:
                child = subprocess.Popen(list(child_args), pass_fds=(lock_fd,))
            except OSError as error:
                print(f"flock supervisor: failed to start child: {error.strerror or error}", file=sys.stderr)
                return 2
            if forwarded_signal is not None and child.poll() is None:
                child.send_signal(forwarded_signal)
            return exit_status(child.wait())
        finally:
            for signum, handler in previous_handlers.items():
                signal.signal(signum, handler)
    finally:
        os.close(lock_fd)


def main(argv: Sequence[str] | None = None) -> int:
    lock_path, child_args = parse_args(sys.argv[1:] if argv is None else argv)
    return run(lock_path, child_args)


if __name__ == "__main__":
    raise SystemExit(main())
