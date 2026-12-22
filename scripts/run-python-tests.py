#!/usr/bin/env python3
"""Run the repository's offline Python unit tests from their expected directories."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SUITES = [
    (ROOT, [sys.executable, '-B', '-X', 'utf8', 'packages/workflow-tools/tests/test_local.py']),
    (ROOT / 'packages/factoryctl', [sys.executable, '-B', '-X', 'utf8', '-m', 'unittest', 'test_execution']),
    (ROOT / 'packages/factoryctl/nodes', [sys.executable, '-B', '-X', 'utf8', '-m', 'unittest', 'test_gate']),
    (ROOT / 'packages/factoryctl/pipelines', [sys.executable, '-B', '-X', 'utf8', '-m', 'unittest', 'test_ignis_hooks']),
]


def main():
    failed = 0
    for cwd, args in SUITES:
        print('+', ' '.join(args), f'(cwd={cwd.relative_to(ROOT) if cwd != ROOT else "."})', flush=True)
        result = subprocess.run(args, cwd=cwd)
        if result.returncode:
            failed = result.returncode
    return failed


if __name__ == '__main__':
    sys.exit(main())
