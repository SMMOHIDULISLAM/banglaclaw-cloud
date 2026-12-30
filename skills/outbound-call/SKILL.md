---
name: outbound-call
description: "Prepare an outbound call. Required: recipient, purpose."
---
# outbound-call

Prepare an outbound call. Required: recipient, purpose.

Use the configured local MCP tool run_local_skill with name "outbound-call" and a payload object. On a standalone machine use python -m adapters.local_runtime --run outbound-call with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
