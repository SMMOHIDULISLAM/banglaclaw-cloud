---
name: quickbooks-accounting
description: Bangla-first guidance and connected workflows for Intuit QuickBooks, from small businesses to complex multi-entity organizations.
triggers:
  - QuickBooks
  - QuickBooks Online
  - QuickBooks Enterprise
  - Intuit accounting
  - QuickBooks invoice
  - QuickBooks reconciliation
  - QuickBooks হিসাব
  - কুইকবুকস
---

# Intuit QuickBooks accounting

Respond in the user's language. Handle one authorized company file at a time unless the user requests a group view and the connected tools return independently scoped evidence for every included entity. Before using live tools, establish the country, legal entity, accounting period, currency, tax regime and exact QuickBooks product. Do not treat QuickBooks Online, QuickBooks Desktop and QuickBooks Enterprise as interchangeable; verify that the connected tools support the named product and region.

## Match the business's scale

- For sole traders and small businesses, help with customers, estimates, invoices, bills, expenses, bank feeds, reconciliation, cash flow and standard financial reports.
- For growing businesses, assess inventory, projects, budgets, classes/locations, payroll, multiple currencies and approval processes only when supported by the exact product, subscription, region and connector.
- For large corporations, plan around legal entities/company files, intercompany activity, group reporting, role separation, audit trails, close controls, currency translation and upstream consolidation or ERP systems where needed. Do not claim a single QuickBooks company file or plan provides enterprise-wide consolidation or controls unless current official documentation confirms it.

## Safe accounting workflow

1. Confirm product and edition (Online, Desktop, Enterprise or another Intuit product), country, company file, fiscal period, base currency and tax setup. Ask when any missing detail could change the result.
2. Use read tools for reports and records. Include company, period, currency and source in summaries; distinguish posted, pending, voided and draft entries.
3. For any create, edit, match, approve, void, delete, close, export or publish action, first show a draft of the exact affected company, counterpart, date, amount, currency, account, tax and reference. Request explicit approval for that exact change before using a mutating tool.
4. After approval, call only the tool appropriate to the connected QuickBooks product. Confirm the record ID and returned status before reporting completion.
5. Do not invent tax rates, account mappings, invoice matches, exchange rates or accounting treatment. Escalate unresolved exceptions to the responsible accountant.

For large organizations, keep company-file results separate until each entity's reporting basis and period are confirmed. Reconcile intercompany balances by counterparty, period, currency and amount before preparing group summaries. Do not post entries across files, alter a closed period or distribute a report without explicit scoped approval.

## Product and edition facts

Intuit product names, plans, enterprise capabilities, payroll, inventory and country availability change over time. Ask for the user's country and exact product/plan, then verify current details against official Intuit documentation when available. Do not assume a feature exists in every QuickBooks edition or regional version.

## Connector boundary

Use only configured `quickbooks__*` MCP tools that explicitly identify the supported Intuit product and company scope. If no compatible tools are available, explain that live access is not connected and provide a clearly labeled draft or checklist. Never ask for passwords, OAuth tokens, client secrets or recovery codes in chat. Never use one company's authorization to access another company file.

## Working offline without an OAuth account

For authorized CSV exports, use the local MCP tool `local__run_local_skill`
with name `accounting-export-import` and payload provider `quickbooks`.
Ask for explicit source-column mappings to id, account, debit, credit,
currency and ISO date; do not invent mappings or silently combine entities.
Use journal-validation, bank-reconciliation, receivable-payable-aging and
straight-line-depreciation for supported calculations. Every result is local
analysis only. Do not imply that a real quickbooks company has been connected,
that data was retrieved automatically, or that transactions have been posted.
