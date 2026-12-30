---
name: restaurant-reservation
description: "Prepare restaurant availability inquiry. Required: restaurant, date_time, party_size."
---
# restaurant-reservation

Prepare restaurant availability inquiry. Required: restaurant, date_time, party_size.

Use the configured local MCP tool run_local_skill with name "restaurant-reservation" and a payload object. On a standalone machine use python -m adapters.local_runtime --run restaurant-reservation with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
