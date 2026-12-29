---
name: deposit-maturity-ladder
description: "Group supplied deposits by contractual maturity date and currency."
version: 1.0.0
triggers:
  - "deposit maturity ladder"
  - "আমানত মেয়াদ তালিকা"
---

# deposit maturity ladder

Group supplied deposits by contractual maturity date and currency.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Compute remaining days from an explicit as-of date; bucket overdue, 0–30, 31–90, 91–365 and beyond. Reconcile totals per currency without conversion unless rates supplied.

## Output and validation
Maturity ladder, concentration and unreconciled items. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
