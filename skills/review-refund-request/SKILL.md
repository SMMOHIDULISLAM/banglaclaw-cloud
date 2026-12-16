---
name: review-refund-request
description: "Reconcile a refund request against redacted purchase, refund and dispute records and a supplied merchant policy for internal review."
triggers:
  - "check a refund request against the records"
  - "টাকা ফেরতের আবেদন যাচাই"
---

# review refund request

Match by the supplied order and charge references. When the request could refer to multiple charges, list candidate IDs and stop the amount decision until the match is resolved. Compare purchase or delivery date to the correct policy window and check any product-condition requirement. Cite the policy clause; conflicting or absent clauses need clarification.

For the matched charge, keep currency and units fixed. Deduplicate refund events by ID and use their latest documented state. Subtract settled refunds from the captured amount. List pending refunds separately and reserve them when calculating the remaining uncommitted amount. Flag missing or inconsistent records. Distinguish that arithmetic ceiling from what the policy allows and the customer requested. An open dispute or pending refund covering the request needs review before any further remedy. Report the evidence, eligibility, outstanding questions and the next internal check. Return an assessment only; do not issue payments or contact anyone.

Adapted for BanglaClaw from [Anthropic's Ticket Deflector](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/ticket-deflector/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
