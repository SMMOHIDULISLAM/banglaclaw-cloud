---
name: credit-review-calendar
description: "Build a review schedule for an existing credit portfolio."
version: 1.0.0
triggers:
  - "credit review calendar"
  - "ঋণ নবায়ন ক্যালেন্ডার"
---

# credit review calendar

## Required inputs
Facility ID, last review, next review date, responsible role, current status.

## Method
Sort dates, group overdue/due soon by explicitly stated as-of date, flag missing owners or dates; never imply approval.

## Output
Prioritized review calendar with exception list.

## Validation
Preserve original evidence and do not alter account status.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
