---
name: map-bid-requirements
description: "Turn a grant or tender notice and its amendments into a response checklist with scoring weights and deadlines."
triggers:
  - "build a bid compliance matrix"
  - "দরপত্রের শর্তের তালিকা তৈরি"
---

# map bid requirements

From the supplied notice and addenda, make one row for each independently checkable obligation. Include clause, obligation, destination in the response, limit or deadline with its original time zone, and status supported by the supplied package inventory. Retain IDs for superseded requirements and indicate their replacements. If priority between documents is unclear, flag the conflict. Distinguish a file listed in an inventory from proof of its contents, signature or length.

Show scored criteria and their published weights separately. Flag missing weights or totals that disagree with the stated maximum. List the question cutoff separately from the submission cutoff. End with outstanding mandatory items in deadline order. If the time zone, owner or evidence is missing, mark it unknown. Produce a checklist only.

Adapted for BanglaClaw from [Anthropic's grant and RFP guidance](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/grant-rfp-writer/reference/drafting.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
