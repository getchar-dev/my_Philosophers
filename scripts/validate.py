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
    # Only top-level "key: value" lines matter here; nested YAML is ignored.
    meta = dict(re.findall(r"^([a-z-]+): +(.+)$", match[1], re.M))
    name, description = meta.get("name", ""), meta.get("description", "")
    if name != ROOT.name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"invalid name: {name!r}")
    if not 0 < len(description) <= 1024 or re.search(r"[<>]", description):
        errors.append(f"invalid description ({len(description)} characters)")
    if ": " in description and description[0] not in "\"'":
        errors.append("description contains ': ', which breaks unquoted YAML")
    if len(text.splitlines()) > 500:
        errors.append("SKILL.md is longer than 500 lines")

    linked = set(re.findall(r"\(references/([^)\s]+)\)", text))
    files = {p.name: p for p in (ROOT / "references").glob("*.md")}
    for missing in sorted(linked - files.keys()):
        errors.append(f"linked but missing: {missing}")
    for orphan in sorted(files.keys() - linked):
        errors.append(f"not linked from SKILL.md: {orphan}")
    for filename, path in sorted(files.items()):
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*\.md", filename):
            errors.append(f"{filename}: use lowercase letters, digits and hyphens")
        body = re.sub(r"^```.*?^```", "", path.read_text(encoding="utf-8"), flags=re.M | re.S)
        headings = re.findall(r"^## (.+)$", body, re.M)
        if headings != SECTIONS:
            errors.append(f"{filename}: sections are {headings}")

    if errors:
        sys.exit("\n".join(errors))
    print(f"OK: {len(files)} philosophers")


if __name__ == "__main__":
    main()
