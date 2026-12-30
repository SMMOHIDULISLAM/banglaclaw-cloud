---
name: flight-inquiry
description: "Prepare flight information inquiry. Required: flight, question."
---
# flight-inquiry

Prepare flight information inquiry. Required: flight, question.

Use the configured local MCP tool run_local_skill with name "flight-inquiry" and a payload object. On a standalone machine use python -m adapters.local_runtime --run flight-inquiry with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
