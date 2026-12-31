import unittest
import json
import hashlib
from pathlib import Path
from adapters.external_catalog import NAMES,run
from executors.local import run as local_run,list_skills
class ExternalTests(unittest.TestCase):
    def test_full_inventory(self):
        self.assertEqual(run("external-catalog-search",{"provider":"firecrawl"})["total"],290)
        self.assertEqual(run("external-catalog-search",{"provider":"hermes"})["total"],185)
        self.assertEqual(run("external-catalog-search",{})["total"],475)
        r=run("external-catalog-search",{"provider":"firecrawl","category":"alexandria","limit":10})
        self.assertEqual(r["total"],253);self.assertEqual(r["next_offset"],10)
        self.assertEqual(run("external-catalog-detail",{"id":r["results"][0]["id"]})["record"],r["results"][0])
    def test_hashes_and_no_source_executable(self):
        root=Path("third-party/firecrawl-catalog")
        data=json.loads((root/"manifest.json").read_text())
        self.assertEqual(len(data["files"]),315)
        for row in data["files"]:
            raw=(root/row["path"]).read_bytes()
            self.assertEqual(hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest(),row["sha"],row["path"])
        self.assertFalse(any(x["name"]=="bank-counterparty-check" for x in list_skills()))
    def test_every_entrypoint(self):
        cases={"external-catalog-search":{},"external-catalog-detail":{"id":"firecrawl/core/firecrawl-scrape"},"firecrawl-local-scrape":{"url":"https://firecrawl.dev"},"firecrawl-local-map":{"url":"https://firecrawl.dev"},"firecrawl-local-crawl":{"url":"https://firecrawl.dev","limit":10},"firecrawl-local-batch":{"urls":["https://firecrawl.dev","https://docs.firecrawl.dev"]},"firecrawl-cloud-plan":{"operation":"search","query":"research"},"mineru":{"operation":"convert","input":"report.pdf","output":"report.json","format":"middle_json","pages":"1-3"},"hermes-local-setup":{"operation":"mcp"}}
        self.assertEqual(set(cases),set(NAMES))
        for name,p in cases.items():
            with self.subTest(name=name):self.assertFalse(local_run(name,p)["executed"])
    def test_bounded_urls(self):
        for url in ("http://example.com","https://localhost","https://127.0.0.1","https://a.internal","https://user:pass@example.com","https://example.com:9999"):
            with self.subTest(url=url),self.assertRaises(ValueError):run("firecrawl-local-scrape",{"url":url})
        with self.assertRaises(ValueError):run("firecrawl-local-crawl",{"url":"https://example.com","limit":100})
        self.assertEqual(run("firecrawl-local-map",{"url":"https://firecrawl.dev"})["environment"],{"FIRECRAWL_CLOUD":"off"})
    def test_mineru(self):
        r=run("mineru",{"operation":"convert","input":"report.pdf","output":"report.json","format":"middle_json","tier":"basic"})
        self.assertEqual(r["steps"][0],["mineru-kit","parse","report.pdf","-f","middle_json","--tier","basic","-o","report.json"])
        for p in ({"input":"../a.pdf","output":"b.md"},{"input":"a.docx","output":"b.md","pages":"1"},{"input":"a.pdf","output":"b.md","pages":"5-2"},{"input":"a.pdf","output":"b.pdf"}):
            with self.subTest(p=p),self.assertRaises(ValueError):run("mineru",{"operation":"convert",**p})
    def test_no_unknown_actions(self):
        with self.assertRaises(ValueError):run("hermes-local-setup",{"operation":"migrate-secrets"})
        with self.assertRaises(ValueError):run("firecrawl-cloud-plan",{"operation":"search","api_key":"fake"})
        with self.assertRaises(ValueError):run("external-catalog-detail",{"id":"../secret"})
