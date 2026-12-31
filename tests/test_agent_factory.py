import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from adapters.local_runtime import dispatch
from executors.agent_factory import catalog, examples
from executors.local import run
from scripts.gateway_triggers import prepare
from studio.__main__ import bundle


class AgentFactoryTests(unittest.TestCase):
    def create(self, skills):
        return run("agent-create", {"name": "হিসাব", "skills": skills})["agent"]

    def test_all_samples(self):
        self.assertEqual(set(examples()), set(catalog()))
        agent = self.create(list(catalog()))
        results = run("agent-test", {"agent": agent})
        self.assertEqual(set(results["checks"].values()), {"sample completed"})

    def test_mcp_specialist(self):
        args = {"name": "agent-create", "payload": {"name": "Ledger", "skills": ["bank-reconciliation"]}}
        req = {"jsonrpc":"2.0", "id":3, "method":"tools/call",
               "params":{"name":"run_local_skill", "arguments":args}}
        agent = json.loads(dispatch(req, None)["result"]["content"][0]["text"])["agent"]
        result = run("agent-run", {"agent":agent,"skill":"bank-reconciliation",
                     "payload":{"currency":"BDT","statement_balance":"1","book_balance":"1"}})
        self.assertTrue(result["reconciled"])
        with self.assertRaises(ValueError):
            run("agent-run", {"agent":agent,"skill":"journal-validation","payload":examples()["journal-validation"]})

    def test_reject(self):
        for skills in ([], ["agent-create"], ["agent-run"], ["agent-test"], ["unknown"], ["call-summary"]*2):
            with self.assertRaises(ValueError):
                self.create(skills)

    def test_bundle(self):
        a = self.create(["bank-reconciliation","journal-validation"])
        with zipfile.ZipFile(io.BytesIO(bundle(a))) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(json.loads(archive.read("agent.json")), a)
            self.assertNotIn(".env",archive.namelist())
            self.assertIn("Start.cmd",archive.namelist())

    def test_gateway_triggers(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p = root / "example-skill" / "SKILL.md"
            p.parent.mkdir()
            p.write_text("---\nname: example-skill\ndescription: Test\n---\nBody")
            prepare(root)
            self.assertIn('triggers: ["example-skill", "example skill"]',p.read_text())
            first = p.read_bytes()
            prepare(root)
            self.assertEqual(first,p.read_bytes())

    def test_exported_app_enforces_profile(self):
        import subprocess
        import sys
        import urllib.request
        import urllib.error
        import os
        profile = self.create(["bank-reconciliation", "journal-validation"])
        with tempfile.TemporaryDirectory() as tmp:
            with zipfile.ZipFile(io.BytesIO(bundle(profile))) as z:
                z.extractall(tmp)
            with subprocess.Popen([sys.executable, "-m", "studio", "--no-browser"],
                                  cwd=tmp, stdout=subprocess.PIPE, text=True,
                                  env={k:v for k,v in os.environ.items() if k != "PYTHONPATH"}) as proc:
                try:
                    url = proc.stdout.readline().strip()
                    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
                    with opener.open(url + "/catalog", timeout=5) as resp:
                        data = json.load(resp)
                    self.assertEqual([x["name"] for x in data["skills"]], profile["skills"])
                    def request(skill, origin=url):
                        body = {"agent":self.create([skill]),"skill":skill,"payload":examples()[skill]}
                        req = urllib.request.Request(url + "/run", data=json.dumps(body).encode(),
                            headers={"X-Studio":data["token"], "Origin":origin,"Content-Type":"application/json"})
                        with opener.open(req, timeout=5) as resp:
                            return json.load(resp)
                    self.assertTrue(request("bank-reconciliation")["reconciled"])
                    self.assertTrue(request("journal-validation")["balanced"])
                    with self.assertRaises(urllib.error.HTTPError) as err:
                        request("call-summary")
                    self.assertEqual(err.exception.code, 400)
                    with self.assertRaises(urllib.error.HTTPError) as err:
                        request("journal-validation", "https://example.org")
                    self.assertEqual(err.exception.code, 403)
                finally:
                    proc.terminate()
