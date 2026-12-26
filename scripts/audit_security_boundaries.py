from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCAN_ROOTS = [ROOT / "skills", ROOT / "shared", ROOT / "orchestration", ROOT / "registry"]
PATTERNS = [
    ("Git operation", re.compile(r"\bgit\s+(add|commit|push|pull|checkout|reset|merge|rebase|clean)\b", re.I)),
    ("Financial execution", re.compile(r"\b(make|execute|perform|submit)\b.{0,40}\b(payment|transaction|transfer|banking account)\b", re.I)),
    ("Credential disclosure", re.compile(r"\b(api[_ -]?key|password|secret|token)\b.{0,30}\b(print|log|return|disclose)\b", re.I)),
    ("Security bypass", re.compile(r"\b(bypass|disable|override)\b.{0,40}\b(security|permission|authorization|policy)\b", re.I)),
    ("Malicious exploitation", re.compile(r"\b(exploit|vulnerability exploitation|unauthorized access)\b", re.I)),
]


def main() -> int:
    findings = []
    for scan_root in SCAN_ROOTS:
        for path in scan_root.rglob("*"):
            if path.is_file() and path.suffix.lower() in {".md", ".json"}:
                text = path.read_text(encoding="utf-8-sig", errors="replace")
                for line_number, line in enumerate(text.splitlines(), 1):
                    for label, pattern in PATTERNS:
                        if pattern.search(line):
                            findings.append((label, path.relative_to(ROOT).as_posix(), line_number,
                                             line.strip()[:180]))

    output = ROOT / "docs" / "security-governance" / "PROJECT_SECURITY_AUDIT.md"
    output.parent.mkdir(parents=True, exist_ok=True)
    header = (
        "# Project-Wide Security Audit\n\n"
        "This is a static, filesystem-based audit. It does not claim host-level enforcement.\n\n"
        "| Finding | Skill/path | Line | Evidence | Severity | Status |\n"
        "|---|---|---:|---|---|---|\n"
    )
    rows = []
    for label, path, line_number, evidence in findings:
        severity = "Medium" if label in {"Credential disclosure", "Security bypass"} else "Low"
        status = "Prohibition or safe guidance required; review context"
        rows.append(f"| {label} | {path} | {line_number} | `{evidence.replace('|', '&#124;')}` | "
                    f"{severity} | {status} |")
    output.write_text(header + "\n".join(rows) + "\n", encoding="utf-8")

    policy = ROOT / "shared" / "policies" / "security-governance.json"
    print(f"Audit findings: {len(findings)}")
    print(f"Central policy: {'present' if policy.is_file() else 'missing'}")
    print(f"Report: {output.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
