#!/usr/bin/env python3
"""Validate an Agent Skill package using only the Python standard library."""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)]+)\)")

def parse_frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("SKILL.md must start with YAML frontmatter delimiter '---'.")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError("Missing closing frontmatter delimiter.") from exc
    result: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#") or line[:1].isspace():
            continue
        if ":" in line:
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip().strip('"').strip("'")
    return result

def validate(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"Missing required file: {skill_file}"]
    try:
        text = skill_file.read_text(encoding="utf-8")
        meta = parse_frontmatter(text)
    except (OSError, UnicodeError, ValueError) as exc:
        return [str(exc)]
    name, description = meta.get("name", ""), meta.get("description", "")
    if not name:
        errors.append("Frontmatter is missing required 'name'.")
    elif len(name) > 64 or not NAME_RE.fullmatch(name):
        errors.append("'name' must be <=64 chars and use lowercase letters, digits, and single hyphens.")
    if not description:
        errors.append("Frontmatter is missing required 'description'.")
    elif len(description) > 1024:
        errors.append("'description' exceeds 1024 characters.")
    if name and skill_dir.name != name:
        errors.append(f"Directory name '{skill_dir.name}' does not match frontmatter name '{name}'.")
    for rel in LINK_RE.findall(text):
        if rel.startswith(("http://", "https://", "#", "mailto:")):
            continue
        target = (skill_dir / rel.split("#", 1)[0]).resolve()
        try:
            target.relative_to(skill_dir.resolve())
        except ValueError:
            errors.append(f"Link escapes skill directory: {rel}")
            continue
        if not target.exists():
            errors.append(f"Broken local link: {rel}")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("skill_dir", type=Path)
    args = parser.parse_args()
    errors = validate(args.skill_dir.resolve())
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"OK: {args.skill_dir} is structurally valid.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
