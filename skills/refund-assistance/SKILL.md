---
name: refund-assistance
description: "Prepare refund request. Required: merchant, order_reference, reason."
---
# refund-assistance

Prepare refund request. Required: merchant, order_reference, reason.

Use the configured local MCP tool run_local_skill with name "refund-assistance" and a payload object. On a standalone machine use python -m adapters.local_runtime --run refund-assistance with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
