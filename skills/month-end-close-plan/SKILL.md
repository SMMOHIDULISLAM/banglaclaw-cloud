---
name: month-end-close-plan
description: "Sequence a month-end close and show which tasks can proceed when evidence or approvals are missing."
triggers:
  - "plan the month-end close"
  - "মাস শেষের হিসাব বন্ধের পরিকল্পনা"
---

# month end close plan

Use the supplied period, task list, deadlines, responsible roles and sign-off evidence. Treat T+1 as the first business day after period end under the supplied working calendar. Use relative days if holidays or working days are unknown.

Build a task table with owner, deadline, prerequisites, evidence, status and next action. Separate independent work from work waiting on a prerequisite. For example, bank reconciliation needs both the cash ledger and final statement. Pending bank evidence can block reconciliation while an independent payroll review proceeds. Carry unresolved blockers through dependent tasks. Flag contradictory or cyclic dependencies and avoid assigning a completion date until resolved.

Distinguish prepared, reviewed and complete using the stated approval criteria. A due date or draft report is insufficient evidence of completion. Identify the earliest outstanding dependency affecting the reporting deadline, who can resolve it and which later deadlines need reassessment. Keep ledger posting, period locking and distribution as proposed steps for the responsible team.

Adapted for BanglaClaw from [Anthropic's close-management instructions](https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f6d2fcdb8a826e036fe4a2c2fa006c6/finance/skills/close-management/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
