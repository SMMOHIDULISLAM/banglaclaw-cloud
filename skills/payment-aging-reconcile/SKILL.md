---
name: payment-aging-reconcile
description: "Build receivable or payable aging from dated open items."
version: 1.0.0
triggers:
  - "payment aging reconcile"
  - "বকেয়া বয়স বিশ্লেষণ"
---

# payment aging reconcile

Build receivable or payable aging from dated open items.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Calculate outstanding per invoice after matched payments and credits, bucket by due date relative to as-of date, isolate disputes and unapplied receipts.

## Output and validation
Aging totals reconciled to supplied control balance. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
