---
name: agent-test
description: "Exercise all skills of a Bangla Claw agent with synthetic sample inputs."
triggers: ["test my agent", "এজেন্ট পরীক্ষা করো"]
---
# agent-test

Exercise all skills of a Bangla Claw agent with synthetic sample inputs.

Understand the user's request in Bangla or English. Use local__list_local_skills to match their purpose to the smallest suitable set. Include just one skill for a specialist. Exclude agent-create, agent-test and agent-run themselves. Never invent skills or promote archived metadata. Explain draft, reference and plan limitations.

Call local__run_local_skill with name agent-test and payload like this example.

```json
{"agent":{"version":1,"name":"Ledger assistant","skills":["bank-reconciliation"]}}
```

Return the exact versioned agent object for reuse or import into Bangla Claw Studio. For creation, also run agent-test with that object and report synthetic results. In later turns select only a skill on the profile, request missing inputs and call agent-run with the same profile. Report the tool result faithfully. Do not claim deployment, external actions or permanent memory.
