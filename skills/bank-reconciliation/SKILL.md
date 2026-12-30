---
name: bank-reconciliation
description: "Supply currency, statement_balance and book_balance, plus any deposits_in_transit, outstanding_checks, unrecorded_bank_credits, unrecorded_bank_charges and signed error adjustments. Review both adjusted balances and differences."
---
# bank-reconciliation

Supply currency, statement_balance and book_balance, plus any deposits_in_transit, outstanding_checks, unrecorded_bank_credits, unrecorded_bank_charges and signed error adjustments. Review both adjusted balances and differences.

Use the configured local MCP tool run_local_skill with name "bank-reconciliation" and a payload object. On a standalone machine use python -m adapters.local_runtime --run bank-reconciliation with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
