---
name: sales-tax-control-reconcile
description: "Reconcile sales-tax ledger to supplied transaction-level report."
version: 1.0.0
triggers:
  - "sales tax control reconcile"
  - "কর নিয়ন্ত্রণ হিসাব মিল"
---

# sales tax control reconcile

Reconcile sales-tax ledger to supplied transaction-level report.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Group taxable, exempt and unclassified transactions; compare ledger tax with reported tax, preserve filing-period boundaries and unresolved adjustments.

## Output and validation
Reconciliation and draft exception list; no tax filing. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
