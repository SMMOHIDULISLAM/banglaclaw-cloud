---
name: call-summary
description: "Supply a user-authorized transcript. Extract first eight nonblank lines only, then manually verify commitments; this is not semantic summarization."
---
# call-summary

Supply a user-authorized transcript. Extract first eight nonblank lines only, then manually verify commitments; this is not semantic summarization.

Use the configured local MCP tool run_local_skill with name "call-summary" and a payload object. On a standalone machine use python -m adapters.local_runtime --run call-summary with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
