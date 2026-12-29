---
name: loan-amortization-check
description: "Compare a supplied loan schedule against contractual principal, rate, frequency and dates."
version: 1.0.0
triggers:
  - "loan amortization check"
  - "ঋণের কিস্তি যাচাই"
---

# loan amortization check

Compare a supplied loan schedule against contractual principal, rate, frequency and dates.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Reconstruct each period using disclosed day-count and rounding. Split principal and interest; reconcile opening minus principal to closing. Flag negative amortization and missing terms.

## Output and validation
Period-by-period discrepancy table and total difference. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
