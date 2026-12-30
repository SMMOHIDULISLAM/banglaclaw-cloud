---
name: journal-validation
description: "Supply records with id, account, date, currency, debit and credit. Check each entry grouped by date and currency separately; review balances before any posting."
---
# journal-validation

Supply records with id, account, date, currency, debit and credit. Check each entry grouped by date and currency separately; review balances before any posting.

Use the configured local MCP tool run_local_skill with name "journal-validation" and a payload object. On a standalone machine use python -m adapters.local_runtime --run journal-validation with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
