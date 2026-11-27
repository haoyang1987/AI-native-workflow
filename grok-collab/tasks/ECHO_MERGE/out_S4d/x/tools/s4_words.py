#!/usr/bin/env python3
"""S4 A 词库入口；调用仓库内的无外网 Node 生成器。"""

from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    result = subprocess.run(["node", str(ROOT / "scripts" / "generate_s4_data.mjs"), "--track", "words"], cwd=ROOT)
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
