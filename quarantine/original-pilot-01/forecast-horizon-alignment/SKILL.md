---
name: forecast-horizon-alignment
description: "Check forecast and actual observations are aligned by origin, target and horizon."
version: 1.0.0
triggers:
  - "forecast horizon alignment"
  - "পূর্বাভাস সময় মিল"
---

# forecast horizon alignment

## Required inputs
Forecast origin, target date, horizon, actual observations and calendar conventions.

## Method
Compute horizon from dates using supplied frequency; identify mismatches, duplicate predictions and absent observations.

## Output
Alignment matrix ready for evaluation.

## Validation
Verify no forecast issued after target; do not impute missing actuals.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
