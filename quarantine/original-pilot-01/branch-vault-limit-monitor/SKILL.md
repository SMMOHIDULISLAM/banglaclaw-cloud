---
name: branch-vault-limit-monitor
description: "Compare supplied opening and closing vault balances to approved internal limits."
version: 1.0.0
triggers:
  - "branch vault limit monitor"
  - "ভল্ট সীমা পর্যবেক্ষণ"
---

# branch vault limit monitor

## Required inputs
Dated balances by currency, approved limits and temporary exceptions.

## Method
Match limits to currency, date and branch; calculate excess and unknown-limit cases; separate overnight from intraday if supplied.

## Output
Dated limit comparison for review.

## Validation
Verify units and effective dates; no assertion of regulatory compliance.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
