---
name: forecast-cash-by-date
description: "Build a dated cash forecast from a supplied opening balance and expected settlements to identify temporary shortfalls."
triggers:
  - "forecast daily cash headroom"
  - "তারিখ ধরে নগদের ঘাটতি দেখান"
---

# Forecast cash by date

Start with the as-of date and available opening cash by currency. Use only redacted supplied records. Match invoices, bills, payouts and recurring schedules by economic event to avoid counting the same receipt or payment twice. Use remaining unpaid amounts. Cash arrives on the supported settlement date. Distinguish a delay measured from invoice issue from one measured after the due date. Exclude already-settled items reflected in the opening balance. Flag disputed amounts, missing dates and unclear matches separately.

Build a running balance in date order. Show daily inflows, outflows, net movement and closing cash. If same-day sequencing is unknown, qualify any intraday conclusion. Identify the first projected negative close, largest shortfall and ending balance per currency. For a supplied delayed-receipt scenario, move that receipt once, recompute the path and show how long the shortfall persists. Label the result as a scenario. When opening cash is unknown, report net movements only and leave absolute shortfalls unknown. Return a forecast worksheet without moving funds.

Adapted for BanglaClaw from [Anthropic's cash flow snapshot](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/cash-flow-snapshot/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
