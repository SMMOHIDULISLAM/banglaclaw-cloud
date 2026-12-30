---
name: agent-email
description: "Prepare email draft. Required: recipient, subject, body."
---
# agent-email

Prepare email draft. Required: recipient, subject, body.

Use the configured local MCP tool run_local_skill with name "agent-email" and a payload object. On a standalone machine use python -m adapters.local_runtime --run agent-email with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
