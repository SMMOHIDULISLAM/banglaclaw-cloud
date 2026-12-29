---
name: invoice-sequence-gap-review
description: "Identify unexplained invoice number gaps within an invoice series."
version: 1.0.0
triggers:
  - "invoice sequence gap review"
  - "চালান সিরিয়াল ফাঁক"
---

# invoice sequence gap review

## Required inputs
Invoice ID, numbering series, issue date, void records and source system.

## Method
Separate each series; detect duplicates and gaps; match voided or cancelled entries; flag evidence gaps without alleging fraud.

## Output
Dated exception report with invoice range references.

## Validation
Check date/series boundaries and exclude documented voids from unresolved gaps.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
