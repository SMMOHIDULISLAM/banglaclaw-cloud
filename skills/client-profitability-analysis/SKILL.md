---
name: client-profitability-analysis
description: "Analyze client-level revenue, direct costs, overhead allocation, contribution margin and effective hourly yield. Use when comparing client profitability, reviewing client margins, or investigating pricing and service effort."
triggers:
  - "analyze client profitability"
  - "compare client margins"
  - "which clients are most profitable"
  - "গ্রাহকভিত্তিক লাভ বিশ্লেষণ করুন"
  - "কোন গ্রাহক বেশি লাভজনক"
---

# Client profitability analysis

## Purpose

Prepare a traceable, client-by-client profitability review from user-supplied records or authorized exports. This is an analysis worksheet, not an accounting-system posting workflow.

## Required inputs

Before calculating, identify the reporting entity, period, currency, accounting basis (cash or accrual), client/project mapping, and whether revenue is gross or net of tax. Ask for a missing item only when it could change the result. Do not mix entities, currencies, periods, or accounting bases in one total.

## Workflow

1. Inventory the supplied invoice, credit-note, receipt, expense, contractor-cost, materials, software, and time records. Record source filename or document ID and the date range. Do not request passwords, API tokens, bank credentials, or unnecessary personal data.
2. Map each revenue and cost row to a client only when the source supports that attribution. Keep ambiguous, shared, and unmatched rows in separate exception lists; do not silently allocate them.
3. Distinguish invoiced/earned revenue from cash collected. Use the accounting basis the user specified. Show tax collected on behalf of an authority separately rather than treating it as revenue unless the supplied accounting policy says otherwise.
4. Calculate direct contribution for each client: client revenue minus supported direct costs. Calculate contribution margin as direct contribution divided by client revenue. If client revenue is zero, report margin as not meaningful rather than dividing by zero.
5. Allocate shared overhead only when the user supplies or approves a reasonable driver (for example, recorded hours, headcount, usage, transaction count, or revenue share). State the driver and its limitations. If no defensible driver is available, leave overhead unallocated and show the amount separately. Do not default to revenue-share allocation without saying so.
6. If overhead is allocated, calculate client operating contribution as direct contribution minus allocated overhead, and operating margin as that result divided by client revenue. Reconcile client totals to the source totals and separately show unallocated amounts, credits, and rounding differences.
7. If time records exist, calculate effective contribution per hour using the same profit measure consistently. Do not infer hours from message counts or project duration estimates.
8. Rank clients by the requested measure (amount, contribution margin, operating contribution, or effective hourly contribution). Do not impose a universal low-margin threshold. Flag candidates for investigation using the user's stated policy, and explain that a high-revenue client may still consume disproportionate service effort.
9. Present a table with client, revenue, direct costs, direct contribution, contribution margin, approved overhead allocation, operating contribution, operating margin, hours (if supplied), and evidence gaps. Include formulas and a reconciliation summary.
10. Stop at analysis. Do not send client messages, change prices, terminate relationships, post journal entries, or alter invoices. Any consequential decision or ledger change requires a separate explicit instruction and the appropriate authorized tool.

## Offline spreadsheet method

Use a copy of the supplied CSV exports. Keep the originals unchanged. Add a normalized client/project key only after checking invoice references and source descriptions. Use a pivot table to sum revenue and direct costs by client. For each client:

- `Direct contribution = Revenue - Direct costs`
- `Contribution margin = Direct contribution / Revenue` (show `N/A` when revenue is zero)
- `Allocated overhead = Total allocable overhead * Client driver / Total driver`
- `Operating contribution = Direct contribution - Allocated overhead`
- `Operating margin = Operating contribution / Revenue` (show `N/A` when revenue is zero)
- `Effective contribution per hour = chosen contribution measure / recorded hours` (show `N/A` when hours are zero or missing)

Use exact decimal arithmetic for currency where possible. State rounding rules. Never count a receipt and its related invoice as two revenue events. Keep partial payments, credit notes, refunds, and inter-client transfers distinct until their treatment is supported by the supplied accounting basis.

## Output and safeguards

Return (1) the client comparison table, (2) the overhead-allocation basis, (3) a reconciliation to supplied totals, (4) unmatched or ambiguous records, and (5) assumptions requiring owner/accountant confirmation. Label estimates and incomplete periods. Do not invent costs, rates, accounting classifications, or tax treatment. If source data is insufficient, return a partial analysis and list the missing evidence rather than filling gaps with zero.

## Example fixture

For a simple illustration only: Client A revenue BDT 15,000 and direct costs BDT 4,500; Client B revenue BDT 10,000 and direct costs BDT 7,200. If the user explicitly chooses revenue-share allocation of BDT 5,000 overhead, allocate BDT 3,000 to A and BDT 2,000 to B. Operating contributions are BDT 7,500 and BDT 800 respectively; combined operating contribution is BDT 8,300 and combined operating margin is 33.2%. This example is not a recommended allocation policy.

## Provenance

Adapted from Open Accountant's `business/client-profitability/SKILL.md` at upstream commit `f5abe381f24b5b7d59f1d0b4a825b14494ff2034`. The original MIT license and copyright notice are retained in `ATTRIBUTION.md`.
