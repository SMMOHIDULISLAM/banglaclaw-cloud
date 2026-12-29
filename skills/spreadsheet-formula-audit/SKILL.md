---
name: spreadsheet-formula-audit
description: "Inspect supplied spreadsheet formulas and expected invariants."
version: 1.0.0
triggers:
  - "spreadsheet formula audit"
  - "এক্সেল সূত্র যাচাই"
---

# spreadsheet formula audit

Inspect supplied spreadsheet formulas and expected invariants.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Check copied-range consistency, external references, hardcoded overrides, divide-by-zero and reconciliation checks; do not run macros.

## Output and validation
Cell-level issues and suggested corrected formulas. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
