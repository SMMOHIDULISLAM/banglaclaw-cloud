---
name: bangla-voice
description: "Prepare Bangla speech text. Required: text."
---
# bangla-voice

Prepare Bangla speech text. Required: text.

Use the configured local MCP tool run_local_skill with name "bangla-voice" and a payload object. On a standalone machine use python -m adapters.local_runtime --run bangla-voice with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
