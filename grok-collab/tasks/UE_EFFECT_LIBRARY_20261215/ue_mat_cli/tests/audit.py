"""Scan distributable files for concrete addresses and credentials, without printing matches."""
import json
import re
import sys
from pathlib import Path

PATTERNS = {
    "drive": r"(?<![A-Za-z0-9\\])[a-z]:[\\/]|(?<![a-z0-9])[a-z]\s*盘(?:符|上|[，。） ])",
    "unc": r"(?<![:/])(?:/{2}|\\{2,})(?!example\.invalid[\\/])[a-z0-9][\w.-]*[\\/]+[\w.-]+",
    "internal_host": r"(?:[a-z0-9-]+\.)*(?:funplus(?:-inc)?\.(?:com|io|cn)|feishu\.cn|larksuite\.com)\b",
    "network_share": r"(?:[\\/]+(?:3d-asset|K2_UE_AssetLib|K2_AssetLib)[\\/]+)|(?:smb|nfs)://",
    "credential": (r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}"
                   r"|xox[abpr]-[A-Za-z0-9-]{10,}|AKIA[A-Z0-9]{16})"
                   r"|(?:api[_-]?key|access[_-]?key|secret|token|password)['\"]?\s*[:=]\s*['\"][^<'\"\s]{8,}"
                   r"|\bBearer\s+[A-Za-z0-9_\-.]{12,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
}


def audit(root):
    failures, files = [], []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts:
            continue
        name = path.relative_to(root).as_posix()
        files.append(name)
        if path.name == "local.config.json":
            failures.append(dict(file=name, kind="local config"))
            continue
        for n, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
            for kind, pattern in PATTERNS.items():
                if re.search(pattern, line, re.I | re.ASCII):
                    failures.append(dict(file=name, line=n, kind=kind))
    return dict(files=files, rules=list(PATTERNS), findings=failures)


if __name__ == "__main__":
    report = audit(Path(__file__).resolve().parents[1])
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(1 if report["findings"] else 0)
