---
name: lc-serial-gap-audit
description: "Detect gaps, duplicates and ordering anomalies in a supplied import LC serial sequence."
version: 1.0.0
triggers:
  - "lc serial gap audit"
  - "এলসি সিরিয়াল যাচাই"
---

# lc serial gap audit

## Required inputs
Serial column, expected sequence scope, branch/year keys and source row references.

## Method
Normalize explicitly documented prefixes and leading zeros; group by branch/year; compare numeric suffixes; distinguish gaps, duplicates, malformed and out-of-order items.

## Output
Exception table with source rows and missing ranges.

## Validation
Check group boundaries and do not infer that cancelled records are missing.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
