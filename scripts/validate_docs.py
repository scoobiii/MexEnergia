#!/usr/bin/env python3
"""Lightweight repository documentation checks; no third-party dependencies."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

markdown = sorted((ROOT / "docs").rglob("*.md"))
if not markdown:
    errors.append("No Markdown documents found under docs/")

for path in markdown:
    text = path.read_text(encoding="utf-8")
    header = "\n".join(text.splitlines()[:8])
    if "GOS3" not in header:
        errors.append(f"{path.relative_to(ROOT)}: missing GOS3 header in first 8 lines")
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
        target = target.strip().split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:", "tel:")):
            continue
        candidate = (path.parent / target).resolve()
        try:
            candidate.relative_to(ROOT)
        except ValueError:
            errors.append(f"{path.relative_to(ROOT)}: link escapes repository: {target}")
            continue
        if not candidate.exists():
            errors.append(f"{path.relative_to(ROOT)}: broken local link: {target}")

mmd = ROOT / "docs/architecture/mex-dataix-cloud.mmd"
if mmd.exists():
    diagram = mmd.read_text(encoding="utf-8")
    if "flowchart" not in diagram and "mindmap" not in diagram:
        errors.append("Architecture diagram must declare flowchart or mindmap")

if errors:
    print("\n".join(f"ERROR: {item}" for item in errors))
    sys.exit(1)

print(f"PASS: {len(markdown)} Markdown documents have GOS3 headers and local links resolve.")
print("PASS: architecture diagram contains a recognized Mermaid diagram declaration.")
