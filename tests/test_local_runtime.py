import json
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from executors.local import run,DRAFTS,list_skills
from adapters.local_runtime import dispatch
from adapters.local_speech import synthesize

class LocalTests(unittest.TestCase):
    def test_accounting_csv(self):
        p={"provider":"xero","mapping":{k:k for k in ("id","account","debit","credit","currency","date")},"csv":"id,account,debit,credit,currency,date\n1,Cash,100.10,,BDT,2026-01-01\n1,Revenue,,100.10,BDT,2026-01-01"}
        for vendor in ("xero","quickbooks","generic"):
            p["provider"]=vendor
            r=run("accounting-export-import",p)
            self.assertTrue(r["validation"]["balanced"])
            self.assertFalse(r["live_connection"])
        p["csv"]=p["csv"].replace(",,100.10",",,90.00")
        self.assertFalse(run("accounting-export-import",p)["validation"]["balanced"])
        p["csv"]="id,id,account,debit,credit,currency,date\n1,1,Cash,10,,BDT,2026-01-01"
        with self.assertRaises(ValueError): run("accounting-export-import",p)
    def test_journal(self):
        r={"id":"J1","account":"Cash","currency":"BDT","date":"2026-01-01","debit":"10.12","credit":"0"}
        out=run("journal-validation",{"records":[r]})
        self.assertFalse(out["balanced"])
        self.assertEqual(out["entries"][0]["difference"],"10.12")
        with self.assertRaises(ValueError): run("journal-validation",{"records":[dict(r,credit="1")]})
    def test_recon(self):
        r=run("bank-reconciliation",{"currency":"BDT","statement_balance":"100","book_balance":"100","deposits_in_transit":"5","outstanding_checks":"10","unrecorded_bank_charges":"5"})
        self.assertTrue(r["reconciled"])
        self.assertEqual(r["adjusted_bank"],"95")
        self.assertFalse(r["posted"])
    def test_aging(self):
        r=run("receivable-payable-aging",{"kind":"AR","as_of":"2026-03-01","records":[{"id":"a","currency":"BDT","due_date":"2026-02-01","open_amount":"12.50"},{"id":"b","currency":"USD","due_date":"2026-03-02","open_amount":"10"}]})
        self.assertEqual(r["currencies"],{"BDT":{"1-30":"12.50"},"USD":{"current":"10"}})
    def test_depreciation(self):
        r=run("straight-line-depreciation",{"currency":"USD","cost":"100000","residual":"10000","months":60})
        self.assertEqual(r["monthly"],"1500.00")
        self.assertEqual(r["last_month_adjusted"],"1500.00")
        tiny=run("straight-line-depreciation",{"currency":"USD","cost":"0.06","residual":"0","months":10})
        self.assertEqual(tiny["last_month_adjusted"],"0.06")
    def test_every_communication_draft(self):
        for name,(action,keys) in DRAFTS.items():
            with self.subTest(name=name):
                r=run(name,{**{k:"পরীক্ষা" for k in keys},"language":"bn"})
                self.assertEqual(r["action"],action)
                self.assertFalse(r["executed"])
                self.assertTrue(r["approval_required"])
                with self.assertRaises(ValueError): run(name,{})
    def test_summary_language_budget(self):
        self.assertEqual(run("call-summary",{"transcript":"A\n\nB"})["key_lines"],["A","B"])
        self.assertEqual(run("call-language-detection",{"text":"বাংলা hello"})["script"],"mixed")
        r=run("call-budget",{"currency":"USD","minutes":"3","rate":"0.056","budget":"0.10"})
        self.assertFalse(r["within_budget"])
        self.assertEqual(r["estimated"],"0.168")
    def test_no_unknown_or_external_tools(self):
        with self.assertRaises(ValueError): run("send-money",{})
        self.assertEqual(len(list_skills()),40)
        req={"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"run_local_skill","arguments":{"name":"send-email-now","payload":{}}}}
        self.assertTrue(dispatch(req,None)["result"]["isError"])
    def test_stdio_actual_process(self):
        lines=[
            {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26"}},
            {"jsonrpc":"2.0","method":"notifications/initialized"},
            {"jsonrpc":"2.0","id":2,"method":"tools/list"},
            {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"run_local_skill","arguments":{"name":"call-language-detection","payload":{"text":"বাংলা"}}}},
            {"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"search_skills","arguments":{"query":"journal"}}}
        ]
        p=subprocess.run([sys.executable,"-m","adapters.local_runtime"],input="\n".join(map(json.dumps,lines))+"\n",text=True,capture_output=True,timeout=10,check=True)
        replies=[json.loads(line) for line in p.stdout.splitlines()]
        self.assertEqual([x["id"] for x in replies],[1,2,3,4])
        self.assertEqual(len(replies[1]["result"]["tools"]),3)
        self.assertEqual(json.loads(replies[2]["result"]["content"][0]["text"])["script"],"Bengali")
        self.assertFalse(replies[3]["result"]["isError"])
    def test_offline_voice_validation(self):
        with self.assertRaises(ValueError): synthesize("hi","bad","out.wav")
        with patch("adapters.local_speech.shutil.which",return_value=None):
            with self.assertRaises(RuntimeError): synthesize("বাংলা","bn","out.wav")
    def test_new_skill_metadata(self):
        from registry.catalog import parse
        for item in list_skills():
            if item["name"] in DRAFTS or item["name"] not in ("deposit-maturity-ladder","customer-concentration-analysis","inventory-count-variance","forecast-interval-calibration","budget-commitment-availability"):
                p=Path("skills")/item["name"]/"SKILL.md"
                self.assertEqual(parse(Path("skills"),p)[0],item["name"])

if __name__=="__main__": unittest.main()
