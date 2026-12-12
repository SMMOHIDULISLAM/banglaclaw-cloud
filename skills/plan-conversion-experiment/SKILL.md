---
name: plan-conversion-experiment
description: "Plan a randomized conversion experiment and check whether eligible traffic can support its target sample."
triggers:
  - "plan a conversion experiment"
  - "এবি পরীক্ষার নকশা করুন"
---

# plan conversion experiment

Define the decision, eligible population, assignment unit, control and proposed change. Specify one primary conversion event, its denominator, observation window, practical minimum effect and a harm metric with a stopping rule. Keep returning units in their original arm. Eligibility must be measurable before the change can influence it.

Record the baseline, absolute or relative effect, power, significance level and planned analysis. When required samples are provided, label them as supplied. Otherwise use a documented calculation appropriate to the design or leave sample size pending. Do not reuse an equal-split power calculation for unequal allocation without checking its assumptions.

For each arm calculate required units divided by (eligible unique units per day × exposure fraction × allocation fraction). Round the longest duration up to whole days. Check allocation sums to one and report an infeasible target if an arm receives zero traffic. Include the outcome maturation window after enrollment and state any longer prespecified calendar requirement. Deliver a draft schedule and decision rules without enrolling users.

Adapted for BanglaClaw from [Corey Haines's A/B testing guidance](https://github.com/coreyhaines31/marketingskills/blob/b985a4d730746020a35e0cc5b40b41ce09b296d4/skills/ab-testing/SKILL.md). [MIT License](../../third-party/market-LICENSE.txt).
