import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import marketplace


class MarketplaceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.index = Path(self.temp.name) / "community-skills.json"
        self.patch = patch.object(marketplace, "COMMUNITY_INDEX", self.index)
        self.patch.start()
        self.addCleanup(self.patch.stop)

    def tearDown(self):
        self.temp.cleanup()

    def test_catalogue_rejects_unsafe_entries(self):
        self.index.write_text(json.dumps([
            {"name": "safe-skill", "description": "Safe example", "repo": "owner/repo",
             "path": "skills/safe-skill/SKILL.md", "ref": "main"},
            {"name": "../bad", "description": "Bad", "repo": "owner/repo",
             "path": "../SKILL.md", "ref": "main"},
            {"name": "bad-ref", "description": "Bad", "repo": "owner/repo",
             "path": "SKILL.md", "ref": "../main"}
        ]), encoding="utf-8")
        items = marketplace.load_community_skills()
        self.assertEqual([item["name"] for item in items], ["safe-skill"])

    def test_search_matches_all_terms(self):
        self.index.write_text(json.dumps([
            {"name": "game-art", "description": "Create game character art",
             "repo": "owner/repo", "path": "skills/game-art/SKILL.md", "ref": "main"}
        ]), encoding="utf-8")
        with patch.object(marketplace.tuner, "discover_skills", return_value=[]):
            self.assertEqual(len(marketplace.search_skills("game character")), 1)
            self.assertEqual(marketplace.search_skills("game finance"), [])

    def test_remote_skill_frontmatter_is_checked(self):
        item = {"name": "remote-skill", "repo": "owner/repo",
                "path": "skills/remote-skill/SKILL.md", "ref": "main"}
        response = type("Response", (), {
            "__enter__": lambda self: self,
            "__exit__": lambda self, *args: None,
            "read": lambda self, size: (
                b"---\nname: remote-skill\ndescription: Remote example\n---\n\n# Skill\n"
            )
        })()
        with patch.object(marketplace.urllib.request, "urlopen", return_value=response):
            self.assertIn("# Skill", marketplace.fetch_community_skill(item))

    def test_remote_skill_with_wrong_name_is_rejected(self):
        item = {"name": "expected-name", "repo": "owner/repo",
                "path": "skills/expected-name/SKILL.md", "ref": "main"}
        response = type("Response", (), {
            "__enter__": lambda self: self,
            "__exit__": lambda self, *args: None,
            "read": lambda self, size: (
                b"---\nname: other-name\ndescription: Remote example\n---\n\n# Skill\n"
            )
        })()
        with patch.object(marketplace.urllib.request, "urlopen", return_value=response):
            with self.assertRaises(ValueError):
                marketplace.fetch_community_skill(item)


if __name__ == "__main__":
    unittest.main()
