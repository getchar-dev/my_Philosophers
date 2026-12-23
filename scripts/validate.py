#!/usr/bin/env python3
"""Check the skill's frontmatter, roster links, reference sections and README sync."""
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SECTIONS = ["Use when", "Avoid when", "Moves", "Example", "Common misreading", "Sources"]
FENCE_RE = re.compile(r"^(`{3,})[^\n]*\n.*?^\1[ \t]*$", re.M | re.S)


def normalize_newlines(text: str) -> str:
    return text.replace("\r\n", "\n")


def parse_frontmatter(text: str) -> tuple[dict[str, str], set[str]]:
    """Parse top-level YAML frontmatter scalars using only the standard library."""
    normalized = normalize_newlines(text)
    match = re.match(r"---\n(.*?)\n---(?:\n|$)", normalized, re.S)
    if not match:
        raise ValueError("SKILL.md: missing frontmatter")

    lines = match.group(1).split("\n")
    meta: dict[str, str] = {}
    plain_keys: set[str] = set()
    i = 0

    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        key_match = re.match(r"^([a-z-]+):(?:[ \t]+(.*))?$", line)
        if not key_match:
            i += 1
            continue
        key = key_match.group(1)
        raw_val = (key_match.group(2) or "").rstrip()

        if raw_val in (">", ">-", "|", "|-"):
            block_lines: list[str] = []
            i += 1
            while i < len(lines):
                nxt = lines[i]
                if nxt.strip() == "" or nxt[0] in (" ", "\t"):
                    block_lines.append(nxt)
                    i += 1
                else:
                    break
            non_empty = [ln for ln in block_lines if ln.strip()]
            indent = min((len(ln) - len(ln.lstrip(" \t")) for ln in non_empty), default=0)
            dedented = [ln[indent:] if len(ln) >= indent else "" for ln in block_lines]
            while dedented and dedented[-1] == "":
                dedented.pop()
            if raw_val.startswith(">"):
                paragraphs: list[list[str]] = [[]]
                for ln in dedented:
                    if ln.strip() == "":
                        paragraphs.append([])
                    else:
                        paragraphs[-1].append(ln.strip())
                value = "\n\n".join(" ".join(p) for p in paragraphs if p)
            else:
                value = "\n".join(dedented)
            meta[key] = value
            continue

        if len(raw_val) >= 2 and raw_val[0] == raw_val[-1] and raw_val[0] in ('"', "'"):
            quote = raw_val[0]
            inner = raw_val[1:-1]
            if quote == '"':
                inner = inner.replace('\\"', '"').replace("\\\\", "\\")
            else:
                inner = inner.replace("''", "'")
            meta[key] = inner
            i += 1
            continue

        meta[key] = raw_val
        plain_keys.add(key)
        i += 1

    return meta, plain_keys


def extract_sections(body: str) -> tuple[list[str], dict[str, str]]:
    """Split a reference doc (with code blocks already removed) into ordered sections."""
    matches = list(re.finditer(r"^## (.+)$", body, re.M))
    headings = [m.group(1) for m in matches]
    sections: dict[str, str] = {}
    for idx, m in enumerate(matches):
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)
        sections[m.group(1)] = body[m.end():end]
    return headings, sections


def validate_repo(repo_root: Path) -> tuple[list[str], int]:
    errors: list[str] = []
    skill_root = repo_root / "skills" / "my-philosophers"
    skill_text = normalize_newlines((skill_root / "SKILL.md").read_text(encoding="utf-8"))

    try:
        meta, plain_keys = parse_frontmatter(skill_text)
    except ValueError as exc:
        return [str(exc)], 0

    name, description = meta.get("name", ""), meta.get("description", "")
    if name != skill_root.name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"invalid name: {name!r}")
    if not 0 < len(description) <= 1024 or re.search(r"[<>]", description):
        errors.append(f"invalid description ({len(description)} characters)")
    if "description" in plain_keys and ": " in description:
        errors.append("description contains ': ', which breaks unquoted YAML")
    if len(skill_text.splitlines()) > 500:
        errors.append("SKILL.md is longer than 500 lines")

    skill_body_no_code = FENCE_RE.sub("", skill_text)
    phil_sec_match = re.search(r"^## Philosophers\s*$(.*?)(?=^## |\Z)", skill_body_no_code, re.M | re.S)
    roster: dict[str, tuple[str, str]] = {}
    if not phil_sec_match:
        errors.append("SKILL.md: missing '## Philosophers' section")
    else:
        for line in phil_sec_match.group(1).splitlines():
            row_match = re.match(
                r"^\|[^|\n]+\|\s*([^|\n]+?)\s*\(([^()\n]+)\)\s*\|[^|\n]+\|\s*\[[^\]\n]+\]\(references/([^)\s]+)\)\s*\|$",
                line.strip(),
            )
            if row_match:
                en_name, ko_name, filename = row_match.group(1).strip(), row_match.group(2).strip(), row_match.group(3)
                if filename in roster:
                    errors.append(f"SKILL.md: duplicate roster entry for {filename}")
                roster[filename] = (en_name, ko_name)

    linked = set(re.findall(r"\(references/([^)\s]+)\)", skill_body_no_code))
    if linked != set(roster.keys()):
        for missing_row in sorted(linked - set(roster.keys())):
            errors.append(f"SKILL.md: reference link missing valid table row: {missing_row}")

    files = {p.name: p for p in (skill_root / "references").glob("*.md")}
    for missing in sorted(linked - files.keys()):
        errors.append(f"linked but missing: {missing}")
    for orphan in sorted(files.keys() - linked):
        errors.append(f"not linked from SKILL.md: {orphan}")

    readme_path = repo_root / "README.md"
    readme_en_path = repo_root / "README.en.md"
    readme_text = normalize_newlines(readme_path.read_text(encoding="utf-8")) if readme_path.exists() else None
    readme_en_text = normalize_newlines(readme_en_path.read_text(encoding="utf-8")) if readme_en_path.exists() else None
    if readme_text is None:
        errors.append("README.md: missing")
    if readme_en_text is None:
        errors.append("README.en.md: missing")

    for filename, (en_name, ko_name) in sorted(roster.items()):
        if en_name not in description:
            errors.append(f"description missing English name: {en_name}")
        if ko_name not in description:
            errors.append(f"description missing Korean name: {ko_name}")
        if readme_text is not None and ko_name not in readme_text:
            errors.append(f"README.md missing Korean name: {ko_name}")
        if readme_en_text is not None and en_name not in readme_en_text:
            errors.append(f"README.en.md missing English name: {en_name}")

    for filename, path in sorted(files.items()):
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*\.md", filename):
            errors.append(f"{filename}: use lowercase letters, digits and hyphens")
        raw_text = normalize_newlines(path.read_text(encoding="utf-8"))
        body_no_code = FENCE_RE.sub("", raw_text)

        if filename in roster:
            expected_h1 = f"# {roster[filename][0]} ({roster[filename][1]})"
            h1_match = re.search(r"^# .+$", body_no_code, re.M)
            if not h1_match or h1_match.group(0).strip() != expected_h1:
                actual = h1_match.group(0).strip() if h1_match else "<missing>"
                errors.append(f"{filename}: H1 is {actual!r}, expected {expected_h1!r}")

        headings, sections_no_code = extract_sections(body_no_code)
        if headings != SECTIONS:
            errors.append(f"{filename}: sections are {headings}")
            continue

        _, raw_sections = extract_sections(raw_text)
        for sec in SECTIONS:
            if not raw_sections.get(sec, "").strip():
                errors.append(f"{filename}: section {sec!r} is empty")

        moves_bullets = re.findall(r"^- .+$", sections_no_code["Moves"], re.M)
        if len(moves_bullets) < 2:
            errors.append(f"{filename}: Moves must have at least 2 bullet lines")

        raw_example = raw_sections["Example"]
        example_no_code = sections_no_code["Example"]
        if "Before:" not in example_no_code or "After:" not in example_no_code:
            errors.append(f"{filename}: Example must contain 'Before:' and 'After:'")
        example_blocks = list(FENCE_RE.finditer(raw_example))
        if len(example_blocks) < 2:
            errors.append(f"{filename}: Example must contain at least 2 fenced code blocks")

        if not re.search(r"https://\S+", sections_no_code["Sources"]):
            errors.append(f"{filename}: Sources must contain an https:// URL")

    return errors, len(files)


def main() -> None:
    errors, count = validate_repo(REPO_ROOT)
    if errors:
        sys.exit("\n".join(errors))
    print(f"OK: {count} philosophers")


if __name__ == "__main__":
    main()
