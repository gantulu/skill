#!/usr/bin/env python3
"""Build portable and runtime-layout ZIP packages for each skill."""
from __future__ import annotations
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
TARGETS = {
    "universal": lambda name: Path(name),
    "claude-code": lambda name: Path(".claude") / "skills" / name,
    "codex": lambda name: Path(".agents") / "skills" / name,
    "gemini-cli": lambda name: Path(".agents") / "skills" / name,
}

def build_package(package: Path, output: Path, target: str) -> Path:
    prefix = TARGETS[target](package.name)
    archive_path = output / f"{package.name}-{target}.zip"
    with ZipFile(archive_path, "w", ZIP_DEFLATED) as archive:
        for source in sorted(package.rglob("*")):
            if source.is_file() and not source.is_symlink():
                relative = source.relative_to(package)
                archive.write(source, (prefix / relative).as_posix())
    return archive_path

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    parser.add_argument("--target", choices=[*TARGETS, "all"], default="all")
    args = parser.parse_args()
    packages = sorted(path.parent for path in SKILLS.glob("*/SKILL.md"))
    if not packages:
        parser.error("No skills/*/SKILL.md packages found.")
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    targets = list(TARGETS) if args.target == "all" else [args.target]
    for package in packages:
        for target in targets:
            result = build_package(package, output, target)
            print(f"Built {result.relative_to(ROOT) if result.is_relative_to(ROOT) else result}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
