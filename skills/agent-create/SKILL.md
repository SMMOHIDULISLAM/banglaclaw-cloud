---
name: agent-create
description: "Build a reusable Bangla Claw agent from one or more supported skill names."
triggers: ["create an agent", "build a specialist", "এজেন্ট তৈরি করো"]
---
# agent-create

Build a reusable Bangla Claw agent from one or more supported skill names.

Understand the user's request in Bangla or English. Use local__list_local_skills to match their purpose to the smallest suitable set. Include just one skill for a specialist. Exclude agent-create, agent-test and agent-run themselves. Never invent skills or promote archived metadata. Explain draft, reference and plan limitations.

Call local__run_local_skill with name agent-create and payload like this example.

```json
{"name":"Ledger assistant","skills":["bank-reconciliation","journal-validation"]}
```

Return the exact versioned agent object for reuse or import into Bangla Claw Studio. For creation, also run agent-test with that object and report synthetic results. In later turns select only a skill on the profile, request missing inputs and call agent-run with the same profile. Report the tool result faithfully. Do not claim deployment, external actions or permanent memory.
