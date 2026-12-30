---
name: sms-draft
description: "Prepare SMS draft. Required: recipient, message."
---
# sms-draft

Prepare SMS draft. Required: recipient, message.

Use the configured local MCP tool run_local_skill with name "sms-draft" and a payload object. On a standalone machine use python -m adapters.local_runtime --run sms-draft with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
