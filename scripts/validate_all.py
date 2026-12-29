#!/usr/bin/env python3
"""Validate every skill package in the repository."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
VALIDATOR = ROOT / "scripts" / "validate_skill.py"

def main() -> int:
    if not SKILLS.is_dir():
        print("ERROR: skills/ directory not found.")
        return 1
    packages = sorted(p.parent for p in SKILLS.glob("*/SKILL.md"))
    if not packages:
        print("ERROR: no skills/*/SKILL.md packages found.")
        return 1
    failed = False
    for package in packages:
        result = subprocess.run([sys.executable, str(VALIDATOR), str(package)], check=False)
        failed = failed or result.returncode != 0
    if failed:
        return 1
    print(f"Validated {len(packages)} skill package(s).")
    return 0

if __name__ == "__main__":
    sys.exit(main())
