---
name: review-restore-drill
description: "Compare a documented recovery exercise with its supplied recovery time, data loss and validation targets."
triggers:
  - "review restore drill evidence"
  - "ব্যাকআপ পুনরুদ্ধার মহড়ার ফল যাচাই করুন"
---

# review restore drill

Review supplied exercise records only. Identify scenario, service, dataset, timezone, cutoff and the stated RTO (maximum recovery time) and RPO (maximum age of recoverable data). Establish which timestamps the plan defines as interruption, accepted service restoration and recovery point. Use the last recoverable transaction or documented data checkpoint. Backup completion time alone does not identify what data was recovered.

Compute elapsed recovery time from the agreed start to validated service acceptance. Compute data age from the recovered checkpoint to the exercise interruption. Compare each independently to its own target; equality meets an inclusive maximum. Keep required integrity checks, application checks and exclusions visible. A completed restore command alone does not prove service acceptance. If acceptance is pending, report elapsed time through cutoff as a lower bound where records establish ongoing interruption. Flag inconsistent chronology, mismatched dataset or missing timestamps before doing arithmetic. Give one row per service with evidence IDs, durations, targets, outcome and next missing record. Limit conclusions to the tested scenario. Do not run a restore or contact production.

Fixture: interruption 09:00, data checkpoint 08:52, accepted service at 09:40, all UTC. With limits of 45 and 5 minutes, recovery time meets its target (40 minutes); data age exceeds its target (8 minutes).

BanglaClaw adaptation of [Anthropic’s audit-support guidance](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/audit-support/SKILL.md), with local evidence rules and synthetic examples. [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
