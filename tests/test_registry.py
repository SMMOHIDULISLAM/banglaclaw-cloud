import tempfile
import unittest
from pathlib import Path
from registry.catalog import build,search

class RegistryTests(unittest.TestCase):
    def test_quarantine_duplicate_and_search(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/"skills"; root.mkdir(); db=Path(d)/"local.db"
            for name in ("alpha","beta"):
                p=root/name; p.mkdir()
                (p/"SKILL.md").write_text(f"---\nname: {name}\ndescription: Bank report\n---\nSame body",encoding="utf-8")
            stats=build(root,db)
            self.assertEqual(stats["quarantined"],1)
            self.assertEqual(len(stats["rejected"]),1)
            self.assertEqual(stats["verified_executable"],0)
            self.assertEqual(search(db,"bank")[0]["status"],"quarantined")
            self.assertEqual(search(db,"%"),[])
            self.assertEqual(search(db,"' OR 1=1 --"),[])
    def test_malformed(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/"skills"; root.mkdir(); p=root/"bad"; p.mkdir()
            (p/"SKILL.md").write_text("bad",encoding="utf-8")
            self.assertEqual(len(build(root,Path(d)/"local.db")["rejected"]),1)
