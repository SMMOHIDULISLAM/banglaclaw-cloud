---
name: tender-security-exposure-register
description: "Track contingent exposure across bid and performance security instruments."
version: 1.0.0
triggers:
  - "tender security exposure register"
  - "দরপত্র জামানত ঝুঁকি"
---

# tender security exposure register

## Required inputs
Instrument identifiers, tender references, amounts, currencies, type, status, release evidence and dates.

## Method
Group by unique instrument and tender, distinguish cash security from guarantees, flag overlapping records without assuming cancellation or double liability.

## Output
Exposure register and documented outstanding uncertainties.

## Validation
Reconcile by currency and status; verify original evidence before asserting release.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
