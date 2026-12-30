---
name: expense-policy-exception-review
description: "Review expense claims against a provided organizational policy."
version: 1.0.0
triggers:
  - "expense policy exception review"
  - "খরচ নীতি ব্যতিক্রম"
---

# expense policy exception review

Review expense claims against a provided organizational policy.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Compare receipts, dates, limits, approval level and duplicate evidence. Flag policy exceptions without guessing eligibility.

## Output and validation
Claim-by-claim review and missing receipt list. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
