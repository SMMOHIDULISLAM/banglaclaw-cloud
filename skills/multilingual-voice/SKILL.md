---
name: multilingual-voice
description: "Prepare speech text in specified language. Required: text, target_language."
---
# multilingual-voice

Prepare speech text in specified language. Required: text, target_language.

Use the configured local MCP tool run_local_skill with name "multilingual-voice" and a payload object. On a standalone machine use python -m adapters.local_runtime --run multilingual-voice with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
