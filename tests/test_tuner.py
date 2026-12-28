import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import tuner


class SkillLibraryTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.source = self.root / "source"
        self.destination = self.root / "home" / ".claude" / "skills"
        self.source.mkdir(parents=True)
        self.content = (
            "---\n"
            "name: sample-skill\n"
            "description: A test skill. Use when testing skill installation.\n"
            "---\n\n"
            "# Sample skill\n\n"
            "Test instructions.\n"
        )
        source_skill = self.source / "sample-skill"
        source_skill.mkdir()
        (source_skill / "SKILL.md").write_text(self.content, encoding="utf-8")
        self.patches = [
            patch.object(tuner, "SKILLS_DIR", self.source),
            patch.object(tuner, "SKILL_INSTALL_ROOT", self.destination),
        ]
        for item in self.patches:
            item.start()
            self.addCleanup(item.stop)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_discover_reads_frontmatter(self):
        skills = tuner.discover_skills()
        self.assertEqual([item["name"] for item in skills], ["sample-skill"])
        self.assertIn("test skill", skills[0]["description"])

    def test_install_writes_skill_file(self):
        stats = tuner.install_skills(["sample-skill"])
        installed = self.destination / "sample-skill" / "SKILL.md"
        self.assertEqual(stats["installed"], 1)
        self.assertEqual(installed.read_text(encoding="utf-8"), self.content)

    def test_dry_run_does_not_write(self):
        stats = tuner.install_skills(["sample-skill"], dry_run=True)
        self.assertEqual(stats["installed"], 1)
        self.assertFalse(self.destination.exists())

    def test_custom_existing_skill_is_preserved(self):
        target = self.destination / "sample-skill"
        target.mkdir(parents=True)
        skill_file = target / "SKILL.md"
        skill_file.write_text("my personal skill", encoding="utf-8")
        stats = tuner.install_skills(["sample-skill"])
        self.assertEqual(stats["skipped"], 1)
        self.assertEqual(skill_file.read_text(encoding="utf-8"), "my personal skill")

    def test_unknown_skill_is_reported(self):
        stats = tuner.install_skills(["missing-skill"])
        self.assertEqual(stats["missing"], 1)
        self.assertFalse(self.destination.exists())

    def test_frontmatter_name_must_match_folder(self):
        wrong = self.source / "wrong-folder"
        wrong.mkdir()
        wrong_content = self.content.replace("sample-skill", "another-skill")
        (wrong / "SKILL.md").write_text(wrong_content, encoding="utf-8")
        skills = tuner.discover_skills()
        self.assertEqual([item["name"] for item in skills], ["sample-skill"])


if __name__ == "__main__":
    unittest.main()
