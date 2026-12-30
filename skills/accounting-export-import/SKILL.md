---
name: accounting-export-import
description: "Map six source columns (id, account, debit, credit, currency, date) explicitly; supply CSV and provider xero, quickbooks or generic. Inspect validation, entry differences and trial balance. Never post."
---
# accounting-export-import

Map six source columns (id, account, debit, credit, currency, date) explicitly; supply CSV and provider xero, quickbooks or generic. Inspect validation, entry differences and trial balance. Never post.

Use the configured local MCP tool run_local_skill with name "accounting-export-import" and a payload object. On a standalone machine use python -m adapters.local_runtime --run accounting-export-import with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
