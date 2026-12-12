---
name: interpret-conversion-experiment
description: "Interpret aggregate A/B conversion results using the prespecified design, uncertainty and harm metrics."
triggers:
  - "interpret an ab test"
  - "এবি পরীক্ষার ফল বুঝিয়ে দিন"
---

# interpret conversion experiment

Confirm assignment unit, eligibility, planned allocation, analysis method, stopping rule and outcome maturity. Validate each arm's converted units and denominator. Flag assignment imbalances or missing outcomes that could invalidate comparison. Use the assigned population for the primary analysis unless the plan specifies a valid common eligibility trigger. Never filter on an action affected by the variant.

Report conversions and rate per arm, variant minus control in percentage points, and relative lift against control when defined. Use an uncertainty interval for the difference and the planned test when supported by the design and counts. For sparse outcomes, repeated users, clustered designs or repeated looks, use an appropriate method or label inference pending. Distinguish the observed effect from the minimum worthwhile effect. Check guardrails before recommending a decision. Early fixed-horizon results are preliminary; do not extend a finished experiment until a desired threshold is crossed. Identify exploratory segments and any missing evidence. Produce a decision brief only.

Adapted for BanglaClaw from [Corey Haines's A/B testing guidance](https://github.com/coreyhaines31/marketingskills/blob/b985a4d730746020a35e0cc5b40b41ce09b296d4/skills/ab-testing/SKILL.md). [MIT License](../../third-party/market-LICENSE.txt).
