---
name: call-language-detection
description: "Supply text; report Bengali and Latin script counts, not guaranteed language identification."
---
# call-language-detection

Supply text; report Bengali and Latin script counts, not guaranteed language identification.

Use the configured local MCP tool run_local_skill with name "call-language-detection" and a payload object. On a standalone machine use python -m adapters.local_runtime --run call-language-detection with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
