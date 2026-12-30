---
name: inbound-reception
description: "Prepare receptionist greeting and escalation. Required: organization, greeting, escalation."
---
# inbound-reception

Prepare receptionist greeting and escalation. Required: organization, greeting, escalation.

Use the configured local MCP tool run_local_skill with name "inbound-reception" and a payload object. On a standalone machine use python -m adapters.local_runtime --run inbound-reception with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
