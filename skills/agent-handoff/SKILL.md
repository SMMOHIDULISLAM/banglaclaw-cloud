---
name: agent-handoff
description: "Prepare agent-to-agent handoff. Required: agent, objective, constraints."
---
# agent-handoff

Prepare agent-to-agent handoff. Required: agent, objective, constraints.

Use the configured local MCP tool run_local_skill with name "agent-handoff" and a payload object. On a standalone machine use python -m adapters.local_runtime --run agent-handoff with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
