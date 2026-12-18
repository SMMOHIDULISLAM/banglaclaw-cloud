---
name: rehearse-runbook
description: "Rehearse a supplied operational runbook on paper against a synthetic incident and find ambiguous recovery steps."
triggers:
  - "tabletop this runbook"
  - "রানবুকের ধাপগুলো কাগজে পরীক্ষা করুন"
---

# Rehearse a runbook

Use only the supplied procedure version, role descriptions and synthetic event sequence. Identify the success condition and initial state. Walk the timeline one event at a time. For each event record the observed state, applicable step, required role, expected evidence and whether the next step is authorized by the written procedure. Treat proposed actions as hypothetical. Do not execute commands, change records or contact anyone.

Exercise a failure or interrupted retry. Check whether the prior action may already have completed, who can verify its state, and whether the documented retry or rollback has a clear precondition. Stop the affected branch when that evidence or authority is missing. Keep independent checks available. Give a minimal proposed wording change for each gap, mark policy choices for the owner, and state which fixture would verify the revision. Report simulated outcomes separately from any documented past run.

Adapted for BanglaClaw from [Anthropic's runbook guidance](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/operations/skills/runbook/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
