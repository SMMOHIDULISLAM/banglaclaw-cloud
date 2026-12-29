---
name: budget-commitment-availability
description: "Calculate available budget net of posted actuals and open commitments."
version: 1.0.0
triggers:
  - "budget commitment availability"
  - "বাজেট বরাদ্দ যাচাই"
---

# budget commitment availability

Calculate available budget net of posted actuals and open commitments.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Use matching period and category; net reversals and avoid counting converted commitments twice; flag negative balances.

## Output and validation
Budget-to-available bridge and reconciliation. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
