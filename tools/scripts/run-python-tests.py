#!/usr/bin/env python3
"""Run the repository's offline Python unit tests from their expected directories."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
SUITES = [
    (ROOT / '.agents/skills/ue-material', [sys.executable, '-B', '-X', 'utf8', '-m', 'unittest', 'discover', '-s', 'tests']),
    (ROOT, [sys.executable, '-B', '-X', 'utf8', 'tools/packages/workflow-tools/tests/test_local.py']),
    (ROOT / 'tools/packages/factoryctl', [sys.executable, '-B', '-X', 'utf8', '-m', 'unittest', 'test_execution']),
    (ROOT / 'tools/packages/factoryctl/nodes', [sys.executable, '-B', '-X', 'utf8', '-m', 'unittest', 'test_gate']),
    (ROOT / 'tools/packages/factoryctl/pipelines', [sys.executable, '-B', '-X', 'utf8', '-m', 'unittest', 'test_ignis_hooks']),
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
