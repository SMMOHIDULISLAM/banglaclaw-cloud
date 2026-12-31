import unittest
from unittest.mock import patch

from adapters.defensive_security import NAMES
from adapters.local_runtime import dispatch
from executors.local import run, list_skills


class DefensiveReviewTests(unittest.TestCase):
    def setUp(self):
        self.findings = [{"id": "F-low", "severity": "low", "status": "open"},
                         {"id": "F-high", "severity": "high", "status": "in_progress"},
                         {"id": "F-resolved", "severity": "critical", "status": "resolved"}]
        self.auth = {"record_id": "A1", "owner_id": "O1", "reviewer_id": "R1",
                     "approval_ref": "REF1", "start_date": "2026-12-01",
                     "end_date": "2026-12-31", "review_date": "2026-12-20",
                     "scope_ids": ["Asset1"], "written_approval_recorded": True}

    def test_authorization_is_not_execution_permission(self):
        out = run("security-authorization-review", self.auth)
        self.assertTrue(out["record_complete"])
        self.assertFalse(out["authorization_verified"])
        self.assertFalse(out["execution_allowed"])
        self.assertFalse(run("security-authorization-review", dict(self.auth, review_date="2027-01-01"))["record_complete"])
        self.assertFalse(run("security-authorization-review", dict(self.auth, written_approval_recorded=False))["record_complete"])
        self.assertFalse(run("security-authorization-review", dict(self.auth, reviewer_id="O1"))["record_complete"])

    def test_triage(self):
        out = run("security-findings-triage", {"records": self.findings})
        self.assertEqual([x["id"] for x in out["unresolved"]], ["F-high", "F-low"])
        self.assertEqual(out["other"][0]["id"], "F-resolved")

    def test_controls(self):
        out = run("security-control-gap-review", {"records": [{"id": "C1", "state": "missing"}, {"id": "C2", "state": "implemented"}]})
        self.assertEqual(out["review_needed"], [{"id": "C1", "state": "missing"}])
        self.assertFalse(out["compliance_certified"])

    def test_remediation(self):
        data = {"as_of": "2026-12-31", "records": [
            {"id": "F1", "owner_id": "O1", "due_date": "2026-12-25", "status": "open"},
            {"id": "F2", "owner_id": "O2", "due_date": "2026-12-01", "status": "done"}]}
        result = run("security-remediation-tracker", data)
        self.assertEqual(result["overdue_count"], 1)
        self.assertEqual(result["records"][0]["days_overdue"], 6)

    def test_verification_requires_independent_reviewer(self):
        data = {"records": [{"id": "F1", "owner_id": "O1", "reviewer_id": "R1", "evidence_ref": "E1", "review_result": "pass"},
                            {"id": "F2", "owner_id": "O1", "reviewer_id": "O1", "evidence_ref": "E2", "review_result": "pass"}]}
        with patch("subprocess.run", side_effect=AssertionError("no shell")), patch("socket.socket", side_effect=AssertionError("no network")):
            out = run("security-remediation-verification", data)
        self.assertTrue(out["records"][0]["eligible_for_human_closure_review"])
        self.assertFalse(out["records"][1]["eligible_for_human_closure_review"])
        self.assertFalse(out["verification_performed"])

    def test_summary_and_mcp(self):
        req = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "run_local_skill", "arguments": {"name": "security-assessment-summary", "payload": {"records": self.findings}}}}
        self.assertFalse(dispatch(req, None)["result"]["isError"])
        result = run("security-assessment-summary", {"records": self.findings})
        self.assertEqual(result["unresolved_severity"], {"low": 1, "high": 1})
        self.assertTrue(set(NAMES) <= {x["name"] for x in list_skills()})

    def test_reject_unsafe_or_malformed_inputs(self):
        for scope in (["https://example.com"], ["192.0.2.1"], ["A;cmd"], ["A1","A1"], []):
            with self.subTest(scope=scope), self.assertRaises(ValueError):
                run("security-authorization-review", dict(self.auth, scope_ids=scope))
        with self.assertRaises(ValueError):
            run("security-authorization-review", dict(self.auth, command="test"))
        with self.assertRaises(ValueError):
            run("security-findings-triage", {"records": [dict(self.findings[0], severity="invalid")]})
        with self.assertRaises(ValueError):
            run("security-findings-triage", {"records": [self.findings[0]]*201})
        with self.assertRaises(ValueError):
            run("security-findings-triage", {"records": [self.findings[0]]*2})
        for name in ("decepticon-run", "security-exploit", "security-shell"):
            with self.assertRaises(ValueError):
                run(name, {})
