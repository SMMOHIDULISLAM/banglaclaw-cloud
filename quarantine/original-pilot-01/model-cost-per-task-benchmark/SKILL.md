---
name: model-cost-per-task-benchmark
description: "Compare agent model cost and task success from supplied evaluation logs."
version: 1.0.0
triggers:
  - "model cost per task benchmark"
  - "মডেল খরচ তুলনা"
---

# model cost per task benchmark

## Required inputs
Task IDs, model, outcome, token counts, quoted rates and retry counts.

## Method
Aggregate total measured cost and success rate by model; attribute retries; normalize on identical task sets; state missing pricing.

## Output
Cost per successful task, latency and caveats.

## Validation
Use supplied dated prices only; no external calls or spending.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
