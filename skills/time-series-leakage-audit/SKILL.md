---
name: time-series-leakage-audit
description: "Review a forecasting dataset and pipeline for temporal leakage."
version: 1.0.0
triggers:
  - "time series leakage audit"
  - "টাইম সিরিজ ডেটা লিকেজ"
---

# time series leakage audit

Review a forecasting dataset and pipeline for temporal leakage.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Check split chronology, publication lags, future-derived features and fit-time preprocessing. Identify where validation crosses the as-of boundary.

## Output and validation
Leakage checklist with corrective experiments. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
