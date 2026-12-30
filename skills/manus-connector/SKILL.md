---
name: manus-connector
description: "Prepare authorized Manus API request. Required: agent_task_id, instruction."
---
# manus-connector

Prepare authorized Manus API request. Required: agent_task_id, instruction.

Use the configured local MCP tool run_local_skill with name "manus-connector" and a payload object. On a standalone machine use python -m adapters.local_runtime --run manus-connector with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
