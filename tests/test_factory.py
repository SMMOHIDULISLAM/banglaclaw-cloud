import json
import tempfile
import unittest
from pathlib import Path
from factory.candidates import plan, stage, render

SPEC={"name":"sample-task","description":"Review sample","bangla_trigger":"নমুনা",
      "required_inputs":"A list","method":"Compare values","output":"Report","checks":"Reconcile totals"}
class FactoryTests(unittest.TestCase):
    def test_stage_no_overwrite_and_no_execution(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/"skills"; root.mkdir(); out=Path(d)/"quarantine"
            pending=plan([SPEC],root)
            self.assertFalse(out.exists())
            report=stage(pending,out,root)
            self.assertEqual(report["verified_executable"],0)
            self.assertEqual(report["candidates"][0]["status"],"quarantined")
            self.assertTrue((out/"sample-task"/"SKILL.md").is_file())
            with self.assertRaises(FileExistsError): stage(pending,out,root)
            with self.assertRaises(ValueError): stage(pending,root/"unsafe",root)
    def test_duplicates_and_invalid_input(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            with self.assertRaises(ValueError): plan([SPEC,SPEC],root)
            with self.assertRaises(ValueError): plan([{**SPEC,"name":"../../evil"}],root)
            with self.assertRaises(ValueError): plan([{**SPEC,"method":"x\n---\ny"}],root)
            p=root/"sample-task"; p.mkdir()
            (p/"SKILL.md").write_text(render(SPEC),encoding="utf-8")
            with self.assertRaises(ValueError): plan([SPEC],root)
    def test_bounded_batch_and_malformed_active(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            with self.assertRaises(ValueError): plan([SPEC]*101,root)
            p=root/"bad"; p.mkdir(); (p/"SKILL.md").write_text("invalid")
            with self.assertRaises(ValueError): plan([SPEC],root)
