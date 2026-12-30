---
name: appointment-scheduling
description: "Prepare appointment inquiry. Required: recipient, date_time, purpose."
---
# appointment-scheduling

Prepare appointment inquiry. Required: recipient, date_time, purpose.

Use the configured local MCP tool run_local_skill with name "appointment-scheduling" and a payload object. On a standalone machine use python -m adapters.local_runtime --run appointment-scheduling with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
