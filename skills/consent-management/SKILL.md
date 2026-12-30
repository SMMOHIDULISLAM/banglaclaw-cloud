---
name: consent-management
description: "Prepare communication consent checklist. Required: purpose, jurisdiction."
---
# consent-management

Prepare communication consent checklist. Required: purpose, jurisdiction.

Use the configured local MCP tool run_local_skill with name "consent-management" and a payload object. On a standalone machine use python -m adapters.local_runtime --run consent-management with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
