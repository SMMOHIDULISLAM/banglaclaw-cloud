# Defensive Security Review Pack

The [Decepticon](https://github.com/BitterSecurity/Decepticon) project by Bitter Security is an external cybersecurity research project. Its repository license is Apache 2.0 (upstream LICENSE blob bc9eae9544ed9be1b0a721cbb35323de37847cf5, reviewed on 2026-12-31). This pack is original Bangla Claw code, inspired by the defensive review workflow, not a Decepticon fork, SDK integration or imported operator skill. No Decepticon engine, offensive tools, install scripts, agent configuration or third-party assets are included.

## Local evidence review

Use `python -m adapters.local_runtime --run NAME` with structured JSON supplied on stdin or call the existing MCP `run_local_skill` tool. All inputs are already-recorded, sanitized evidence identifiers; the handlers never read evidence files or contact another system. Use synthetic data for testing. No secret, host, URL, command, scan, remote execution, model call, exploit, or automated remediation is supported. An opaque record ID labels an existing record, not a network target.

| Skill | Exact input schema |
|---|---|
| security-authorization-review | record_id, owner_id, reviewer_id, approval_ref, start_date, end_date, review_date, scope_ids (1–100 opaque IDs), written_approval_recorded (boolean) |
| security-findings-triage | records: [{id, severity, status}] |
| security-control-gap-review | records: [{id, state}] |
| security-remediation-tracker | as_of, records: [{id, owner_id, due_date, status}] |
| security-remediation-verification | records: [{id, owner_id, reviewer_id, evidence_ref, review_result}] |
| security-assessment-summary | records: [{id, severity, status}] |

Dates are YYYY-MM-DD. IDs are 1–64 ASCII letters/numbers/underscore/hyphen, beginning with a letter. Maximum 200 rows. No duplicate record IDs. Severity values: critical, high, medium, low, informational. Finding status: open, in_progress, resolved, accepted. Control state: implemented, partial, missing, unknown. Remediation status: open, in_progress, done. Review result: pass, fail, pending.

Example (PowerShell, synthetic):
```powershell
'{"records":[{"id":"F1","severity":"high","status":"open"},{"id":"F2","severity":"low","status":"resolved"}]}' | python -m adapters.local_runtime --run security-assessment-summary
```

A complete authorization record is **not** proof of legal permission and cannot enable execution. Independently validate signed authorization and evidence with the relevant system owner. A remediation result only reflects supplied reviewer assertions; it is not a technical retest or assurance opinion. Retain evidence in an authorized access-controlled evidence store, not the Git repository or shared agent memory.

## Gateway configuration correction

The PR #14 GitHub Actions unit-test job succeeded; its separate container startup check failed because the runtime rejected the top-level model key and storage.type. This pack removes the rejected configuration blocks, keeps model selection via deployment environment and uses runtime storage defaults. Storage behavior, MCP discovery, authenticated gateway startup and tenant isolation still need staging validation; the existing CI smoke test remains enabled. Do not deploy with real bank or customer records.
