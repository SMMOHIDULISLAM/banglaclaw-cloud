---
name: inventory-reorder-plan
description: "Estimate stock cover and pack-rounded replenishment from dated inventory and sales records."
triggers:
  - "plan inventory replenishment"
  - "মজুত পুনঃক্রয়ের হিসাব"
---

# inventory reorder plan

Work per SKU, variant and location. State the stock count date, lead time, unit, unit cost and currency. For each of the last 7 and 28 calendar days' windows, divide observed net units sold by days available for sale. Flag stockout days, unreliable counts, incomplete history, promotions and one-off bulk orders. With no available days the rate is unknown. With reliable zero demand, show idle stock at cost and skip the cover and reorder calculation. Never substitute an unknown rate with zero.

Use the higher reliable rate to stress-test shelf cover. Check dated inbound receipts in chronological order: an arrival after shelf exhaustion leaves a gap even if total inbound looks sufficient. Show the gap separately. Size on the representative 28-day rate. Show any seasonal adjustment as a separate supported scenario.

Use the stated target days after delivery, or label 60 days as a planning assumption. Target units = (target days + lead days) × sizing rate. Subtract usable on-hand units and confirmed inbound due within that horizon, once each. Unknown quantity or timing requires a conditional estimate. Floor the shortfall at zero. Round a positive shortfall up to a whole pack and disclose excess units and cost. Flag a supplier minimum or excessive overstock for decision. Show units, packs and estimated cost per currency. Return a planning table only.

Adapted for BanglaClaw from [Anthropic's inventory planner](https://github.com/anthropics/knowledge-work-plugins/blob/5e504ae11498f2b8daa30d86b7dab97b2ecd8092/small-business/skills/inventory-planner/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
