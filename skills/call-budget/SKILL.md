---
name: call-budget
description: "Supply minutes, rate, budget and currency as decimal strings; calculate estimated cost and reject over-budget plans before outside action."
---
# call-budget

Supply minutes, rate, budget and currency as decimal strings; calculate estimated cost and reject over-budget plans before outside action.

Use the configured local MCP tool run_local_skill with name "call-budget" and a payload object. On a standalone machine use python -m adapters.local_runtime --run call-budget with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
