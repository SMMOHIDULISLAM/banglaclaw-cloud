import json
import re
import unittest
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
INDEX_PATH = SKILLS / "ai-agent-skills-index.json"
NAME_PATTERN = re.compile(r"^[a-z][a-z0-9-]{0,63}$")


class CuratedAgentSkillTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
        cls.packs = cls.index["packs"]

    def test_catalog_has_twenty_packs_and_one_thousand_contiguous_skills(self):
        self.assertEqual(self.index["total_packs"], 20)
        self.assertEqual(self.index["total_skills"], 1000)
        self.assertEqual(len(self.packs), 20)
        self.assertEqual([pack["pack_id"] for pack in self.packs], list(range(1, 21)))
        expected_start = 1
        for pack in self.packs:
            with self.subTest(pack=pack["runtime_name"]):
                self.assertEqual(pack["skill_count"], 50)
                self.assertEqual(pack["catalog_range"], [expected_start, expected_start + 49])
                expected_start += 50
        self.assertEqual(expected_start, 1001)

    def test_every_pack_has_valid_native_metadata_and_exactly_fifty_skill_headings(self):
        for pack in self.packs:
            with self.subTest(pack=pack["runtime_name"]):
                path = ROOT / pack["path"]
                self.assertTrue(path.is_file())
                text = path.read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\n"))
                frontmatter = text.split("---", 2)[1]
                name_match = re.search(r'^name: ("(?:[^"\\]|\\.)*")$', frontmatter, re.M)
                description_match = re.search(r'^description: ("(?:[^"\\]|\\.)*")$', frontmatter, re.M)
                self.assertIsNotNone(name_match)
                self.assertIsNotNone(description_match)
                name = json.loads(name_match.group(1))
                description = json.loads(description_match.group(1))
                self.assertEqual(name, pack["runtime_name"])
                self.assertEqual(path.parent.name, name)
                self.assertRegex(name, NAME_PATTERN)
                self.assertLessEqual(len(name), 64)
                self.assertLessEqual(len(description), 500)
                headings = re.findall(r"^### (\d{4})\. (.+)$", text, re.M)
                self.assertEqual(len(headings), 50)
                expected_ids = [f"{number:04d}" for number in range(pack["catalog_range"][0], pack["catalog_range"][1] + 1)]
                self.assertEqual([number for number, _ in headings], expected_ids)
                self.assertIn("## How to apply this pack", text)
                self.assertIn("## Family workflow and safeguards", text)
                self.assertIn("## Completion check", text)
                self.assertIn("Bangla", text)
                self.assertGreaterEqual(len(re.findall(r'^\d+\. ', text, re.M)), 8)
                self.assertGreaterEqual(len(re.findall(r'^  - "', frontmatter, re.M)), 1)

    def test_index_matches_exactly_the_prefixed_pack_directories(self):
        indexed_names = {pack["runtime_name"] for pack in self.packs}
        disk_names = {path.parent.name for path in SKILLS.glob("bc-pack-*/SKILL.md")}
        self.assertEqual(indexed_names, disk_names)
        self.assertEqual(len(indexed_names), 20)

    def test_runtime_names_do_not_collide_with_existing_skills(self):
        names = []
        for path in SKILLS.glob("*/SKILL.md"):
            frontmatter = path.read_text(encoding="utf-8").split("---", 2)[1]
            match = re.search(r'^name:\s*["\']?([a-z][a-z0-9-]{0,63})', frontmatter, re.M)
            self.assertIsNotNone(match, str(path))
            names.append(match.group(1))
        duplicates = [name for name, count in Counter(names).items() if count > 1]
        self.assertEqual(duplicates, [])


if __name__ == "__main__":
    unittest.main()
