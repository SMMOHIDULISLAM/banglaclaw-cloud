"""Offline evidence review. No scanner, external service, shell or attack runner."""
from collections import Counter
from datetime import date
import re

NAMES = {
    "security-authorization-review": "Review the completeness and dates of an internal assessment authorization record.",
    "security-findings-triage": "Rank already-recorded security findings using supplied severity and status.",
    "security-control-gap-review": "Summarize gaps against a supplied defensive control checklist.",
    "security-remediation-tracker": "Summarize overdue corrective actions and ownership.",
    "security-remediation-verification": "Review supplied remediation evidence and independent reviewer records; never retest a system.",
    "security-assessment-summary": "Aggregate recorded security findings for an internal management report.",
}
SEVERITIES = ("critical", "high", "medium", "low", "informational")
STATUSES = ("open", "in_progress", "resolved", "accepted")
CONTROL_STATES = ("implemented", "partial", "missing", "unknown")


def keys(value, expected):
    if not isinstance(value, dict) or set(value) != set(expected):
        raise ValueError("invalid fields")


def ident(value):
    # Use opaque local record IDs, not host names, addresses, URLs or commands.
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,63}", value):
        raise ValueError("use an opaque record identifier")
    return value


def day(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError("use YYYY-MM-DD")
    return date.fromisoformat(value)


def choice(value, options):
    if not isinstance(value, str) or value not in options:
        raise ValueError("invalid choice")
    return value


def rows(values, schema):
    if not isinstance(values, list) or not 1 <= len(values) <= 200:
        raise ValueError("1–200 records required")
    seen = set()
    for row in values:
        keys(row, schema)
        rid = ident(row["id"])
        if rid in seen:
            raise ValueError("duplicate ID")
        seen.add(rid)
        yield row


def findings(values):
    result = []
    for row in rows(values, ("id", "severity", "status")):
        result.append({"id": ident(row["id"]),
                       "severity": choice(row["severity"], SEVERITIES),
                       "status": choice(row["status"], STATUSES)})
    return result


def authorization(p):
    keys(p, ("record_id", "owner_id", "reviewer_id", "approval_ref",
             "start_date", "end_date", "review_date", "scope_ids", "written_approval_recorded"))
    for key in ("record_id", "owner_id", "reviewer_id", "approval_ref"):
        ident(p[key])
    start, end, review = [day(p[k]) for k in ("start_date", "end_date", "review_date")]
    scope = p["scope_ids"]
    if not isinstance(scope, list) or not 1 <= len(scope) <= 100:
        raise ValueError("1–100 opaque asset IDs required")
    scope = [ident(s) for s in scope]
    if len(set(scope)) != len(scope) or start > end or type(p["written_approval_recorded"]) is not bool:
        raise ValueError("invalid scope or dates")
    checks = {"approval_recorded": p["written_approval_recorded"],
              "date_in_range": start <= review <= end,
              "separate_reviewer": p["owner_id"] != p["reviewer_id"]}
    return {"record_id": p["record_id"], "checks": checks,
            "record_complete": all(checks.values()), "scope_count": len(scope),
            "authorization_verified": False, "execution_allowed": False,
            "note": "Completeness review only. Independently confirm owner authorization, scope and rules of engagement."}


def triage(p):
    keys(p, ("records",))
    data = findings(p["records"])
    data.sort(key=lambda x: (SEVERITIES.index(x["severity"]), x["id"]))
    return {"unresolved": [r for r in data if r["status"] in ("open", "in_progress")],
            "other": [r for r in data if r["status"] not in ("open", "in_progress")],
            "severity_source": "user_supplied_not_independently_validated"}


def controls(p):
    keys(p, ("records",))
    data = []
    for r in rows(p["records"], ("id", "state")):
        data.append({"id": ident(r["id"]), "state": choice(r["state"], CONTROL_STATES)})
    return {"counts": dict(Counter(r["state"] for r in data)),
            "review_needed": [r for r in data if r["state"] != "implemented"],
            "compliance_certified": False}


def remediation(p):
    keys(p, ("as_of", "records"))
    as_of = day(p["as_of"])
    data = []
    for r in rows(p["records"], ("id", "owner_id", "due_date", "status")):
        status = choice(r["status"], ("open", "in_progress", "done"))
        due = day(r["due_date"])
        data.append({"id": ident(r["id"]), "owner_id": ident(r["owner_id"]),
                     "status": status, "due_date": due.isoformat(),
                     "days_overdue": max(0, (as_of - due).days) if status != "done" else 0})
    data.sort(key=lambda x: (-x["days_overdue"], x["id"]))
    return {"records": data, "overdue_count": sum(x["days_overdue"] > 0 for x in data)}


def verification(p):
    keys(p, ("records",))
    data = []
    for r in rows(p["records"], ("id", "owner_id", "reviewer_id", "evidence_ref", "review_result")):
        outcome = choice(r["review_result"], ("pass", "fail", "pending"))
        owner, reviewer, evidence = map(ident, (r["owner_id"], r["reviewer_id"], r["evidence_ref"]))
        data.append({"id": ident(r["id"]), "evidence_ref": evidence,
                     "review_result": outcome, "independent_reviewer": owner != reviewer,
                     "eligible_for_human_closure_review": outcome == "pass" and owner != reviewer})
    return {"records": data, "verification_performed": False,
            "note": "Evidence references and reviewer assertions are not independently verified; no live retest."}


def summary(p):
    keys(p, ("records",))
    data = findings(p["records"])
    active = [r for r in data if r["status"] in ("open", "in_progress")]
    return {"finding_count": len(data), "status_counts": dict(Counter(r["status"] for r in data)),
            "unresolved_severity": dict(Counter(r["severity"] for r in active)),
            "management_review_required": True, "assurance_opinion": False}


HANDLERS = dict(zip(NAMES, (authorization, triage, controls, remediation, verification, summary)))


def run(name, payload):
    if name not in HANDLERS:
        raise ValueError("unsupported defensive skill")
    return {"mode": "offline_evidence_review", "external_execution": False,
            **HANDLERS[name](payload)}
