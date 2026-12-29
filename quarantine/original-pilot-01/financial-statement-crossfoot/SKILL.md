---
name: financial-statement-crossfoot
description: "Validate arithmetic and cross-statement links in provided financial statements."
version: 1.0.0
triggers:
  - "financial statement crossfoot"
  - "আর্থিক বিবরণী যোগফল যাচাই"
---

# financial statement crossfoot

## Required inputs
Statements, reporting period, currency units and comparative balances.

## Method
Recalculate subtotals; check assets equal liabilities plus equity; compare cash movement, opening and closing cash where provided.

## Output
Cross-foot and cross-reference exception table.

## Validation
Check signs and reporting units; no audit opinion.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
