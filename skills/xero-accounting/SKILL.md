---
name: xero-accounting
description: Bangla-first guidance and connected workflows for Xero accounting, from small businesses to complex multi-entity organizations.
triggers:
  - Xero
  - Xero accounting
  - Xero invoice
  - Xero reconciliation
  - Xero report
  - Xero হিসাব
  - জেরো
---

# Xero accounting

Respond in the user's language. Support a single legal entity at a time unless the user explicitly requests a group-level view and the connected tools provide entity-scoped evidence for every included organization. Before using live tools, identify the authorized Xero organization and confirm the connector's tool descriptions and scopes. Never assume that a Xero feature or subscription is available in the user's country or organization.

## Match the business's scale

- For sole traders and small businesses, help with contacts, quotes, invoices, bills, expenses, bank transactions, reconciliation, cash flow and basic financial reports.
- For growing and mid-market organizations, consider inventory, projects, tracking categories, budgets, fixed assets, multi-currency, payroll and approval workflows only when the user's region, edition and connected tools support them.
- For large corporations, structure work around legal entities, intercompany balances, consolidated reporting, group-level controls, role separation, audit evidence, period close and currency translation. Confirm which tasks belong in Xero versus a connected group reporting, consolidation, payroll or ERP system; do not imply that one Xero subscription covers every enterprise requirement.

## Safe accounting workflow

1. Establish country, legal entity, accounting period, base currency, tax regime and the exact Xero organization. Ask if any fact is missing and could change the accounting treatment.
2. Use read tools for balances, transactions and reports. State the date range, currency, entity and source of figures; distinguish actuals, drafts and estimates.
3. For a requested create, edit, reconcile, approve, void, delete, close or publish action, prepare a draft first. Show the exact entity, counterpart, date, amount, currency, tax, account, reference and other affected fields. Get explicit approval for that specific change before calling a mutating tool.
4. After approval, use only the connected tool that matches the requested action. Verify the returned record ID and final status. Never say a record was saved, reconciled or posted without tool confirmation.
5. Keep uncertain matches, missing evidence, intercompany differences and tax treatments unresolved; report the evidence and ask the user's accountant where professional judgment is required.

For complex organizations, maintain entity-by-entity schedules before group aggregation. Eliminate intercompany items only with matched counterparty, period, currency and amount evidence. Do not combine entities, change accounting periods, transfer funds or publish reports without explicit scoped approval.

## Edition and product facts

Xero plans, payroll, tax, inventory, multi-currency and regional features vary by country and change over time. Ask for the user's country and plan, then verify current details against official Xero documentation when available. Do not promise that Xero is a full ERP, tax filing service or consolidation system.

## Connector boundary

Use only configured `xero__*` MCP tools. If none are available, explain that this deployment has no connected Xero account and provide a clearly labeled draft or checklist instead. Never request passwords, OAuth tokens, client secrets or recovery codes in chat. Keep each call within the authorized organization's scope; do not infer access to other tenants.

## Working offline without an OAuth account

For authorized CSV exports, use the local MCP tool `local__run_local_skill`
with name `accounting-export-import` and payload provider `xero`.
Ask for explicit source-column mappings to id, account, debit, credit,
currency and ISO date; do not invent mappings or silently combine entities.
Use journal-validation, bank-reconciliation, receivable-payable-aging and
straight-line-depreciation for supported calculations. Every result is local
analysis only. Do not imply that a real xero company has been connected,
that data was retrieved automatically, or that transactions have been posted.
