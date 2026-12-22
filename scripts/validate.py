#!/usr/bin/env python3
"""Check the skill's frontmatter, roster links and reference sections."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "skills" / "my-philosophers"
SECTIONS = ["Use when", "Avoid when", "Moves", "Example", "Common misreading", "Sources"]


def main():
    errors = []
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        sys.exit("SKILL.md: missing frontmatter")
    meta = dict(line.split(": ", 1) for line in match[1].splitlines())
    name, description = meta.get("name", ""), meta.get("description", "")
    if name != ROOT.name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"invalid name: {name!r}")
    if not 0 < len(description) <= 1024 or re.search(r"[<>]", description):
        errors.append(f"invalid description ({len(description)} characters)")
    if ": " in description:
        errors.append("description contains ': ', which breaks unquoted YAML")
    if len(text.splitlines()) > 500:
        errors.append("SKILL.md is longer than 500 lines")

    linked = set(re.findall(r"\(references/([a-z]+\.md)\)", text))
    files = {p.name: p for p in (ROOT / "references").glob("*.md")}
    for missing in sorted(linked - files.keys()):
        errors.append(f"linked but missing: {missing}")
    for orphan in sorted(files.keys() - linked):
        errors.append(f"not linked from SKILL.md: {orphan}")
    for filename, path in sorted(files.items()):
        headings = re.findall(r"^## (.+)$", path.read_text(encoding="utf-8"), re.M)
        if headings != SECTIONS:
            errors.append(f"{filename}: sections are {headings}")

    if errors:
        sys.exit("\n".join(errors))
    print(f"OK: {len(files)} philosophers")


if __name__ == "__main__":
    main()
