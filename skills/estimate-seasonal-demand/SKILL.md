---
name: estimate-seasonal-demand
description: "Estimate demand over a dated seasonal window from comparable selling periods."
triggers:
  - "estimate seasonal demand"
  - "মৌসুমি চাহিদার হিসাব করুন"
---

# estimate seasonal demand

Identify the SKU, location, upcoming dates and current nonseasonal daily rate. Compare the same event phase or season last year with its preceding baseline. Record net units, available selling days and rates for both windows. Divide the seasonal daily rate by the baseline daily rate. Comparing unadjusted totals across unequal windows distorts the factor.

Check that both windows actually cover comparable trading conditions. Flag stockouts, promotions, moving festival dates and a zero baseline. With no reliable comparison, leave the historical factor unknown. Keep any owner-supplied estimate as a separate labeled scenario. A factor from one year is provisional.

Split the forecast into seasonal and ordinary selling days. Apply the factor only inside its supported window and show units for each segment, the combined forecast and the unadjusted comparison. Separate demand before an expected delivery from demand the delivery could serve. Do not turn this demand estimate into a purchase order.

Adapted for BanglaClaw from [Anthropic's inventory planner](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/inventory-planner/reference/seasonality.md). [Upstream license](../../third-party/business-LICENSE.txt).
