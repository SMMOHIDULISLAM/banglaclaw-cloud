---
name: profile-numeric-distribution
description: "Summarize the shape and coverage of a numeric measure across comparable groups."
triggers:
  - "profile a numeric distribution"
  - "সংখ্যার বণ্টন বিশ্লেষণ করুন"
---

# profile numeric distribution

Identify one measured variable, its units, row grain, grouping and sampling scope. Keep identifiers out of the arithmetic. Count rows, missing or invalid values, observed zeros and usable values per group. Keep different units separate. Unless a supplied rule says otherwise, retain valid zeros and extreme values. Record how invalid text and missing values were treated.

For each comparable group compute min, median, mean and max over usable observations. Report no estimate for an empty group and avoid inferring a distribution shape from a tiny group. If asked for percentiles, state the method. Compare pooled results using individual observations or sufficient counts and sums; never average group medians to estimate the pooled median. Explain a material mean–median difference with observed values. Label findings as sample descriptions and give one next check tied to the data.

Adapted for BanglaClaw from [Anthropic's explore-data instructions](https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f6d2fcdb8a826e036fe4a2c2fa006c6/data/skills/explore-data/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
