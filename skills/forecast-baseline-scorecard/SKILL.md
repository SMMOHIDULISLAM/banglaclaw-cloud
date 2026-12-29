---
name: forecast-baseline-scorecard
description: "Compare model forecasts to a naive and seasonal baseline."
version: 1.0.0
triggers:
  - "forecast baseline scorecard"
  - "পূর্বাভাস মডেল তুলনা"
---

# forecast baseline scorecard

Compare model forecasts to a naive and seasonal baseline.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Join by forecast origin and horizon; compute MAE and RMSE; use percentage measures only where denominator valid. Report missing predictions.

## Output and validation
Horizon-level aligned benchmark table. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
