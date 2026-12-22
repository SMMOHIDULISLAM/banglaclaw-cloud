---
name: track-support-update-promises
description: "Reconcile explicit promises of customer updates against supplied ticket events and a reporting cutoff."
triggers:
  - "check promised support updates"
  - "গ্রাহককে আপডেট দেওয়ার সময় যাচাই করুন"
---

# track support update promises

Use only the supplied redacted timeline. Establish the cutoff, timezone, ticket, promise scope and promised update time. Preserve the original offset when comparing times. Ask for the service calendar if a business-hours deadline needs one. A vague promise such as “soon” has an unknown due time. Record resolution deadlines separately.

For each promise, look for a customer-visible message after the promise and at or before the cutoff that addresses the same topic. An internal note, unrelated reply, draft, or closed ticket alone does not satisfy it. Mark fulfilled on time when the message falls on or before the due time, fulfilled late when after it, pending before the due time, due now at the exact cutoff, or overdue after it. When visibility, ordering or the deadline is unclear, state what is unknown. Count each promise once. Link multiple promises to one message only if its content covers each one. Preserve a revised commitment and its history; mark the original superseded only if a documented change was communicated before the original deadline.

Return ticket alias, promised update, due time, evidence, status, owner if known and next action. Prepare a draft queue only. Do not contact customers or create reminders.

Adapted for BanglaClaw from [Anthropic’s customer-escalation instructions](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/customer-escalation/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
