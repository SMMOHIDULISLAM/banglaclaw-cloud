---
name: skill-regression-evidence-register
description: "Organize candidate skill evaluation evidence by version and test case."
version: 1.0.0
triggers:
  - "skill regression evidence register"
  - "স্কিল রিগ্রেশন প্রমাণ"
---

# skill regression evidence register

## Required inputs
Skill IDs, versions, fixture IDs, actual/expected results, date and environment.

## Method
Map every fixture to skill version and status; mark failures, skipped tests and stale evidence; distinguish automated tests from review.

## Output
Evidence register and unresolved test coverage.

## Validation
Verify version/hash match and no promotion based on missing results.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
