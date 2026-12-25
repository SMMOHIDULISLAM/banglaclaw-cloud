---
name: verify-offboarding-evidence
description: "Review whether records substantiate timely removal of each in-scope account or entitlement."
triggers:
  - "check offboarding evidence"
  - "প্রবেশাধিকার প্রত্যাহারের প্রমাণ যাচাই করুন"
---

# verify offboarding evidence

Use supplied redacted exit instructions, system inventory, policy deadline and timestamped evidence. Record the effective departure time and review cutoff with offsets. Make one row per required system, account alias and entitlement. Record the ticket request, acceptance, authoritative effective removal time and latest observed state separately. A request, queued job, ticket closure or silent activity log alone cannot establish removal. Keep unrelated accounts and environments separate.

For each row give two conclusions: observed state at its evidence timestamp, and whether timely removal is supported. A complete authoritative inactive snapshot proves inactivity as of that observation. A snapshot taken after the deadline alone leaves the removal time unknown. Affirm on-time removal when a scoped effective event or inactive observation covering the required removal window supports it. An account still active after the deadline is an exception even if subsequently removed. Preserve re-grants, conflicting snapshots and approved exceptions separately. Exclude later-than-cutoff evidence from the as-of result. If sessions, delegated roles or local accounts are explicitly in scope, give them separate rows. State any inventory gaps. Work offline without logging in or changing access.

Fixture: cutoff 12:00 UTC, deadline 10:00 UTC. A closed ticket at 09:30 with an inactive snapshot at 11:00 supports inactive at 11:00; timeliness unknown. An effective removal at 10:00 meets an inclusive deadline. A separate application still active at 10:15 requires follow-up.

BanglaClaw adaptation of [Anthropic’s audit-support guidance](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/audit-support/SKILL.md), with local evidence rules and synthetic examples. [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
