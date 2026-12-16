---
name: check-rate-mix-shift
description: "Explain why an overall rate changed when segment sizes shifted between two periods."
triggers:
  - "check for a segment mix shift"
  - "গ্রুপের অনুপাত বদলানোর প্রভাব দেখুন"
---

# Check a rate for a change in segment mix

Use a supplied two-period table of event counts and eligible totals for mutually exclusive segments. Confirm the event definition, observation window and denominator are comparable. Flag overlap, missing segments, impossible counts and zero denominators. Do not substitute zero for an unknown segment rate.

For each period, divide total events by total eligible units and report segment rates and denominator shares. Compute a comparison holding the earlier shares fixed: multiply each later segment rate by its earlier denominator share and sum. If a required later rate is unavailable, report the observed totals and explain why the full comparison cannot be computed.

Report changes in percentage points. Using the earlier shares, the fixed-mix rate minus the earlier overall rate measures within-segment change. The later overall rate minus the fixed-mix rate measures the contribution from changing shares under this convention. Check that both components sum to the observed change before rounding. Flag a reversal when the overall direction opposes every comparable segment. Describe the arithmetic and avoid attributing an individual outcome or a cause from these totals.

Adapted for BanglaClaw from [Anthropic's statistical analysis guidance](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/data/skills/statistical-analysis/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
