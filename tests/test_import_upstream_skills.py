import importlib.util
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "import_upstream_skills.py"
SPEC = importlib.util.spec_from_file_location("import_upstream_skills", SCRIPT)
IMPORTER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = IMPORTER
SPEC.loader.exec_module(IMPORTER)


class ImporterTests(unittest.TestCase):
    def test_source_paths_are_limited_to_category_and_skill(self):
        self.assertTrue(IMPORTER.safe_source_path("development/react-patterns"))
        self.assertFalse(IMPORTER.safe_source_path("../outside/skill"))
        self.assertFalse(IMPORTER.safe_source_path("development/../skill"))
        self.assertFalse(IMPORTER.safe_source_path("development/skill/more"))
        self.assertFalse(IMPORTER.safe_source_path("/development/skill"))

    def test_runtime_names_are_valid_and_unique(self):
        item = {"path": "ai-research/agent-evaluation", "name": "agent-evaluation"}
        first = IMPORTER.stable_runtime_name(item, set())
        second = IMPORTER.stable_runtime_name(item, {first})
        self.assertRegex(first, r"^[a-z][a-z0-9-]{0,63}$")
        self.assertRegex(second, r"^[a-z][a-z0-9-]{0,63}$")
        self.assertNotEqual(first, second)
        self.assertLessEqual(len(second), 64)

    def test_long_description_is_capped_without_breaking_yaml(self):
        result = IMPORTER.short_description("A useful phrase. " + "detail " * 200, "fallback")
        self.assertLessEqual(len(result), 500)
        self.assertTrue(result.endswith("…"))

    def test_duplicate_names_get_category_specific_trigger(self):
        item = {"path": "ai-research/agent-evaluation", "name": "agent-evaluation"}
        triggers = IMPORTER.triggers_for(item, {"agent-evaluation"})
        self.assertEqual(triggers, ["ai research agent evaluation"])

    def test_unique_multiword_skill_keeps_simple_and_specific_triggers(self):
        item = {"path": "development/react-patterns", "name": "react-patterns"}
        triggers = IMPORTER.triggers_for(item, set())
        self.assertEqual(triggers, ["react patterns", "development react patterns"])

    def test_frontmatter_is_replaced_but_body_is_retained(self):
        source = "---\nname: old-name\ndescription: old description\nmetadata:\n  author: example\n---\n# Useful skill\n\nDo the work.\n"
        body = IMPORTER.frontmatter_body(source)
        self.assertEqual(body, "# Useful skill\n\nDo the work.")
        rendered = IMPORTER.make_skill_markdown(
            {"path": "development/useful-skill", "name": "useful-skill", "description": "A useful skill"},
            source,
            "upstream-development-useful-skill",
            set(),
            "0123456789abcdef",
        )
        self.assertIn('name: "upstream-development-useful-skill"', rendered)
        self.assertIn('description: "A useful skill"', rendered)
        self.assertIn('  - "useful skill"', rendered)
        self.assertIn("# Useful skill", rendered)
        self.assertNotIn("author: example", rendered)

    def test_daily_quota_counts_all_imports_from_same_utc_day(self):
        now = datetime(2026, 12, 28, 12, 0, tzinfo=timezone.utc)
        entries = {
            "today-a": {"status": "imported", "imported_at": "2026-12-28T01:00:00+00:00"},
            "today-b": {"status": "imported", "imported_at": "2026-12-28T11:59:00+00:00"},
            "yesterday": {"status": "imported", "imported_at": "2026-12-27T23:59:59+00:00"},
            "pending": {"status": "pending-daily-limit"},
        }
        self.assertEqual(IMPORTER.remaining_daily_capacity(100, entries, now), 98)
        self.assertEqual(IMPORTER.remaining_daily_capacity(1, entries, now), 0)

    def test_license_text_classifier_flags_restrictions_and_recognizes_permissive_licenses(self):
        self.assertEqual(IMPORTER.classify_license_text("Apache License Version 2.0"), "Apache-2.0")
        self.assertEqual(IMPORTER.classify_license_text("MIT License. Permission is hereby granted, free of charge."), "MIT")
        self.assertEqual(IMPORTER.classify_license_text("PROPRIETARY. You may not distribute these materials."), "restricted")


if __name__ == "__main__":
    unittest.main()
