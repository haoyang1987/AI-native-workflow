#!/usr/bin/env python3
"""S4 B 漫画入口；调用仓库内的无外网 Node/Pillow 等价流程。"""

from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    result = subprocess.run(["node", str(ROOT / "scripts" / "generate_s4_data.mjs"), "--track", "comics"], cwd=ROOT)
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
