---
name: review-vendor-minimum
description: "Check a proposed basket against a supplier's shipment or line minimum and quantify a pack top-up."
triggers:
  - "check supplier order minimum"
  - "সরবরাহকারীর ন্যূনতম অর্ডার যাচাই করুন"
---

# review vendor minimum

Read the supplier's stated minimum, its scope (line, shipment or period), units or currency, and which charges count. Group eligible lines by supplier, shipment and currency. If scope or freight treatment is unclear, present conditional results. Do not combine different shipments or currencies to satisfy a minimum.

Calculate eligible subtotal, minimum and remaining gap. For a supplied top-up candidate, divide the gap by eligible value per whole pack and round up. Show added packs, units, cost, resulting eligible subtotal and amount above the minimum. For a unit-based minimum use eligible units per pack. Distinguish excess above the vendor minimum from all additional stock bought beyond the original demand plan. At the supported daily sales rate show extra days of stock; a zero or unknown rate leaves this duration undefined.

Compare feasible candidate packs when supplied and disclose budget, shelf-life or storage constraints. If the original basket qualifies, leave it intact. If no justified top-up fits the constraints, flag the shortfall and show the option to defer or seek different terms. Return a worksheet only.

Adapted for BanglaClaw from [Anthropic's inventory planner](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/inventory-planner/reference/velocity_and_reorder.md). [Upstream license](../../third-party/business-LICENSE.txt).
