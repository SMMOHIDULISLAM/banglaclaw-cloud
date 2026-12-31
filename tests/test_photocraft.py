import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
from adapters.photocraft import NAMES, plan, execute, args_for
from executors.local import run,list_skills

SAMPLES={
"photocraft-inspect":{"input":"a.psd"},
"photocraft-convert":{"input":"a.psd","output":"b.png"},
"photocraft-invert":{"input":"a.png","output":"b.png"},
"photocraft-web-export":{"input":"a.psd","output":"b.webp","quality":85},
"photocraft-metadata-scrub":{"input":"a.jpg","output":"b.jpg"},
"photocraft-layered-save":{"input":"a.psd","output":"b.psd"},
"photocraft-batch-export":{"files":[{"input":"a.psd","output":"a.png"},{"input":"b.psd","output":"b.png"}]},
"photocraft-command-discovery":{},
"photocraft-layer-review":{"input":"a.psd"},
"photocraft-mcp-setup":{}}

class PhotoTests(unittest.TestCase):
    def test_every_skill(self):
        self.assertEqual(set(SAMPLES),set(NAMES))
        for name,p in SAMPLES.items():
            with self.subTest(name=name):
                result=run(name,p)
                self.assertFalse(result["executed"])
                self.assertEqual(result["skill"],name)
                self.assertTrue(result["approval_required"])
        self.assertEqual(len([x for x in list_skills() if x["name"] in NAMES]),10)
    def test_arguments(self):
        step=plan("photocraft-web-export",SAMPLES["photocraft-web-export"])["steps"][0]
        self.assertEqual(args_for(step,"a.psd","b.webp"),["convert","a.psd","b.webp","--metadata","scrub","--quality","85"])
        step=plan("photocraft-invert",SAMPLES["photocraft-invert"])["steps"][0]
        self.assertIn("image.adjustments.invert",args_for(step,"a.png","b.png"))
    def test_reject_invalid(self):
        for name in ("../a.png","-x.png","a\\b.png","a:foo.png","CON.png","x.exe"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                plan("photocraft-inspect",{"input":name})
        for payload in ({"input":"a.png","output":"a.png"},{"input":"a.png","output":"b.png","quality":10},{"input":"a.png","output":"b.webp","quality":False}):
            with self.assertRaises(ValueError): plan("photocraft-web-export",payload)
        with self.assertRaises(ValueError): plan("photocraft-batch-export",{"files":[{"input":"a.psd","output":"x.png"},{"input":"b.psd","output":"X.png"}]})
    def test_mock_local_execution(self):
        with tempfile.TemporaryDirectory() as d:
            inp=Path(d)/"in";out=Path(d)/"out";inp.mkdir();out.mkdir()
            (inp/"a.psd").write_bytes(b"fixture not a real image")
            def fake(args,**kwargs):
                self.assertFalse(kwargs["shell"]); self.assertEqual(args[1],"convert")
                Path(args[3]).write_bytes(b"mock output")
                return SimpleNamespace(stdout=b"ok",stderr=b"font warning")
            with patch("adapters.photocraft.shutil.which",return_value="/mock/photocraft-cli"),patch("adapters.photocraft.subprocess.run",side_effect=fake):
                r=execute("photocraft-convert",SAMPLES["photocraft-convert"],inp,out)
                self.assertTrue(r["executed"]);self.assertEqual((out/"b.png").read_bytes(),b"mock output")
                self.assertEqual(r["results"][0]["warnings"],"font warning")
                with self.assertRaises(ValueError): execute("photocraft-convert",SAMPLES["photocraft-convert"],inp,out)
                with self.assertRaises(ValueError): execute("photocraft-convert",SAMPLES["photocraft-convert"],inp,inp)
            self.assertEqual((inp/"a.psd").read_bytes(),b"fixture not a real image")
    def test_binary_missing(self):
        with tempfile.TemporaryDirectory() as d:
            inp=Path(d)/"in";out=Path(d)/"out";inp.mkdir();out.mkdir()
            with patch("adapters.photocraft.shutil.which",return_value=None), self.assertRaises(RuntimeError):
                execute("photocraft-command-discovery",{},inp,out)
    def test_mcp_plan_no_subprocess(self):
        with patch("adapters.photocraft.subprocess.run") as proc:
            self.assertEqual(run("photocraft-layer-review",{"input":"a.psd"})["mcp_steps"][2]["name"],"render_preview")
            proc.assert_not_called()
