import io,json,tempfile,unittest
from pathlib import Path
from registry.catalog import build
from adapters.staging_probe import online_request,local_mcp
class FakeResponse(io.BytesIO):
    pass
class FakeOpener:
    def open(self,request,timeout):
        assert request.full_url=="https://openrouter.ai/api/v1/chat/completions"
        assert request.get_header("Authorization")=="Bearer TEST-ONLY"
        data=json.loads(request.data)
        assert data["model"]=="openrouter/free" and data["max_tokens"]==16
        return FakeResponse(json.dumps({"model":"mock/free","choices":[{"message":{"content":"ঠিক"}}],"usage":{"total_tokens":2}}).encode())
class StagingTests(unittest.TestCase):
    def test_mock_provider(self):
        r=online_request("TEST-ONLY",FakeOpener())
        self.assertTrue(r["ok"]); self.assertTrue(r["bangla_check"]); self.assertNotIn("TEST-ONLY",str(r))
        self.assertFalse(online_request("",FakeOpener())["ok"])
    def test_local_stdio_process(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/"skills"; p=root/"alpha"; p.mkdir(parents=True)
            (p/"SKILL.md").write_text("---\nname: alpha\ndescription: bank review\n---\nBody",encoding="utf-8")
            db=Path(d)/"test.db"; build(root,db)
            r=local_mcp(db); self.assertTrue(r["ok"]); self.assertFalse(r["live_hermes_client"])
