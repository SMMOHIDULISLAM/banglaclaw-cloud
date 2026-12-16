---
name: review-order-exceptions
description: "Build a prioritized internal worklist from a redacted order snapshot and stated fulfillment, delivery or refund windows."
triggers:
  - "find overdue order exceptions"
  - "বিলম্বিত অর্ডারের তালিকা"
---

# review order exceptions

Start with the supplied snapshot time, time zone and promise for each milestone. Match each promise to its own event: label creation, dispatch, delivery and refund settlement are different. Use the supplied calendar for business-day promises. If a date, zone, holiday rule or threshold could change the finding, flag the missing detail. For a pending milestone with a comparable deadline, show how late it is; a deadline exactly at the snapshot is due now. Separate historical late completions from still-open exceptions.

Group repeated snapshots by order and milestone. Use the latest timestamped evidence at or before the cutoff; retain conflicting states with their source IDs. Produce one row per open order with all its affected milestones, evidence, urgency reason, responsible role and next internal check. Count unique orders separately from exception lines. List inconclusive cases separately. Keep all recommendations offline.

Adapted for BanglaClaw from [Anthropic's Ticket Deflector](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/ticket-deflector/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
