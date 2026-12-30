---
name: receivable-payable-aging
description: "Supply kind AR/AP, as_of ISO date and records with id, currency, due_date, open_amount. Review overdue balances by currency and age bucket."
---
# receivable-payable-aging

Supply kind AR/AP, as_of ISO date and records with id, currency, due_date, open_amount. Review overdue balances by currency and age bucket.

Use the configured local MCP tool run_local_skill with name "receivable-payable-aging" and a payload object. On a standalone machine use python -m adapters.local_runtime --run receivable-payable-aging with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
