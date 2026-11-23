---
name: ticket-triage
description: "Classify a customer support request and recommend routing."
triggers:
  - "triage ticket"
  - "অভিযোগ শ্রেণিবিন্যাস"
---

# ticket triage

Extract the symptom, timing and affected service from the supplied message. Assess urgency and impact separately. Identify possible duplicates only from supplied tickets. Return category, priority with reason, suggested owner and the most useful missing fact.

Respond in the language of the request. Use only available evidence and tools.

<!-- BanglaClaw adaptation. Source: https://github.com/anthropics/knowledge-work-plugins/blob/2baf6d1eded3cd7aeff0b5c5918601a5799189b4/customer-support/skills/ticket-triage/SKILL.md . License: ../../third-party/business-LICENSE.txt -->
