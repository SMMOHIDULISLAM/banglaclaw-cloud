import unittest
import tempfile
from pathlib import Path
from adapters.hermes_registry import dispatch
from adapters.openrouter_config import check
from registry.catalog import build
class AdapterTests(unittest.TestCase):
    def test_config_no_key_leak(self):
        secret="mock-only"
        cfg={"BANGLACLAW_BASE_URL":"https://openrouter.ai/api/v1","BANGLACLAW_MODEL":"openrouter/free","OPENAI_API_KEY":secret}
        self.assertTrue(check(cfg)["ready_for_staging_test"])
        self.assertNotIn(secret,str(check(cfg)))
        self.assertFalse(check({})["ready_for_staging_test"])
    def test_read_only_mcp(self):
        def req(method,params={}): return {"jsonrpc":"2.0","id":1,"method":method,"params":params}
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/"skills"; p=root/"alpha"; p.mkdir(parents=True)
            (p/"SKILL.md").write_text("---\nname: alpha\ndescription: Bank report\n---\nBody",encoding="utf-8")
            db=Path(d)/"reg.db"; build(root,db)
            self.assertIn("protocolVersion",dispatch(req("initialize"),db)["result"])
            self.assertEqual(len(dispatch(req("tools/list"),db)["result"]["tools"]),1)
            data=dispatch(req("tools/call",{"name":"search_skills","arguments":{"query":"bank"}}),db)
            self.assertIn("quarantined",str(data))
            self.assertIn("error",dispatch(req("tools/call",{"name":"execute"}),db))
            self.assertIn("error",dispatch(req("tools/call",{"name":"search_skills","arguments":{"query":"bank","limit":999}}),db))
