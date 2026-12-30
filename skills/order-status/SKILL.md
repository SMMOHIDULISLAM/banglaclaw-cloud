---
name: order-status
description: "Prepare order status request. Required: merchant, order_reference."
---
# order-status

Prepare order status request. Required: merchant, order_reference.

Use the configured local MCP tool run_local_skill with name "order-status" and a payload object. On a standalone machine use python -m adapters.local_runtime --run order-status with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
