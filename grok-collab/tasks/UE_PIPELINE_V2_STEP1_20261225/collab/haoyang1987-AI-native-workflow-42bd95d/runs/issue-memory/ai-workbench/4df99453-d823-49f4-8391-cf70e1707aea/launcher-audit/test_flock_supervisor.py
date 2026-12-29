from __future__ import annotations

import errno
import fcntl
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path


SUPERVISOR = Path(__file__).with_name("flock_supervisor.py")


def child_write_then_sleep() -> str:
    return (
        "import pathlib, sys, time; "
        "pathlib.Path(sys.argv[1]).write_text('started'); "
        "time.sleep(float(sys.argv[2]))"
    )


class FlockSupervisorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        self.lock_path = self.root / "launcher.lock"
        self.lock_path.touch()

    def tearDown(self) -> None:
        self.tempdir.cleanup()

    def command(self, *child_args: str) -> list[str]:
        return [sys.executable, str(SUPERVISOR), str(self.lock_path), "--", *child_args]

    def wait_for_file(self, path: Path) -> None:
        deadline = time.monotonic() + 3
        while time.monotonic() < deadline:
            if path.exists():
                return
            time.sleep(0.02)
        self.fail(f"timed out waiting for {path.name}")

    def assert_lock_available(self, expected: bool) -> None:
        fd = os.open(self.lock_path, os.O_RDWR)
        try:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                acquired = True
            except OSError as error:
                if error.errno not in (errno.EACCES, errno.EAGAIN):
                    raise
                acquired = False
            finally:
                if acquired:
                    fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)
        self.assertEqual(acquired, expected)

    def test_contention_does_not_start_child(self) -> None:
        marker = self.root / "marker"
        fd = os.open(self.lock_path, os.O_RDWR)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            completed = subprocess.run(
                self.command(sys.executable, "-c", child_write_then_sleep(), str(marker), "0.1"),
                capture_output=True,
                text=True,
                check=False,
            )
        finally:
            fcntl.flock(fd, fcntl.LOCK_UN)
            os.close(fd)
        self.assertEqual(completed.returncode, 3)
        self.assertFalse(marker.exists())
        self.assertIn("child was not started", completed.stderr)

    def test_normal_sigterm_waits_for_child_then_releases_lock(self) -> None:
        marker = self.root / "marker"
        process = subprocess.Popen(
            self.command(sys.executable, "-c", child_write_then_sleep(), str(marker), "30"),
        )
        self.wait_for_file(marker)
        self.assert_lock_available(False)
        process.terminate()
        self.assertEqual(process.wait(timeout=3), 143)
        self.assert_lock_available(True)

    def test_supervisor_death_keeps_inherited_lock_until_child_exits(self) -> None:
        marker = self.root / "marker"
        process = subprocess.Popen(
            self.command(sys.executable, "-c", child_write_then_sleep(), str(marker), "1.0"),
        )
        self.wait_for_file(marker)
        process.kill()
        process.wait(timeout=3)
        self.assert_lock_available(False)
        time.sleep(1.2)
        self.assert_lock_available(True)

    def test_symlink_lock_is_rejected_before_child_starts(self) -> None:
        target = self.root / "target.lock"
        target.touch()
        self.lock_path.unlink()
        self.lock_path.symlink_to(target)
        marker = self.root / "marker"
        completed = subprocess.run(
            self.command(sys.executable, "-c", child_write_then_sleep(), str(marker), "0.1"),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(completed.returncode, 2)
        self.assertFalse(marker.exists())
        self.assertIn("must not be a symlink", completed.stderr)


if __name__ == "__main__":
    unittest.main()
