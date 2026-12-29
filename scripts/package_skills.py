#!/usr/bin/env python3
"""Build portable ZIP packages for every skill using only the standard library."""
from __future__ import annotations
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    packages = sorted(p.parent for p in SKILLS.glob("*/SKILL.md"))
    if not packages:
        parser.error("No skills/*/SKILL.md packages found.")
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    for package in packages:
        target = output / f"{package.name}.zip"
        with ZipFile(target, "w", ZIP_DEFLATED) as archive:
            for path in sorted(package.rglob("*")):
                if path.is_file() and not path.is_symlink():
                    archive.write(path, path.relative_to(package.parent))
        print(f"Built {target.relative_to(ROOT) if target.is_relative_to(ROOT) else target}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
