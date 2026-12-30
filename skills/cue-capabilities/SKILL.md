---
name: cue-capabilities
description: "Prepare read-only Cue capability inquiry. Required: agent_task_id."
---
# cue-capabilities

Prepare read-only Cue capability inquiry. Required: agent_task_id.

Use the configured local MCP tool run_local_skill with name "cue-capabilities" and a payload object. On a standalone machine use python -m adapters.local_runtime --run cue-capabilities with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
