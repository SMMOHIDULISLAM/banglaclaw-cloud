---
name: credit-turnover-reconciliation
description: "Reconcile credited account turnover to stated business collections."
version: 1.0.0
triggers:
  - "credit turnover reconciliation"
  - "হিসাব টার্নওভার মিল"
---

# credit turnover reconciliation

Reconcile credited account turnover to stated business collections.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Separate transfers, loan credits, reversals and genuine collections using supplied classifications; preserve unknown items and reconcile total credits.

## Output and validation
Monthly bridge with unresolved classifications. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
