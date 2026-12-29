from __future__ import annotations
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_skill import validate

class ValidateSkillTests(unittest.TestCase):
    def test_valid_skill(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "sample-skill"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\nname: sample-skill\ndescription: A valid sample skill.\n---\n\n# Sample\n",
                encoding="utf-8",
            )
            self.assertEqual(validate(skill), [])

    def test_missing_frontmatter(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "sample-skill"
            skill.mkdir()
            (skill / "SKILL.md").write_text("# Missing metadata\n", encoding="utf-8")
            self.assertTrue(validate(skill))

    def test_invalid_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "bad_name"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\nname: Bad_Name\ndescription: Invalid name.\n---\n",
                encoding="utf-8",
            )
            self.assertTrue(validate(skill))

    def test_broken_local_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "sample-skill"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\nname: sample-skill\ndescription: Link test.\n---\n[missing](missing.md)\n",
                encoding="utf-8",
            )
            self.assertTrue(any("Broken local link" in e for e in validate(skill)))

if __name__ == "__main__":
    unittest.main()
