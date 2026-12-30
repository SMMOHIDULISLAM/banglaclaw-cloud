---
name: meeting-assistant
description: "Prepare meeting agenda and notes template. Required: topic, agenda."
---
# meeting-assistant

Prepare meeting agenda and notes template. Required: topic, agenda.

Use the configured local MCP tool run_local_skill with name "meeting-assistant" and a payload object. On a standalone machine use python -m adapters.local_runtime --run meeting-assistant with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
