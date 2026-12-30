---
name: straight-line-depreciation
description: "Supply cost, residual, months and currency. Review monthly depreciation rounded down to cents and the final-period adjustment."
---
# straight-line-depreciation

Supply cost, residual, months and currency. Review monthly depreciation rounded down to cents and the final-period adjustment.

Use the configured local MCP tool run_local_skill with name "straight-line-depreciation" and a payload object. On a standalone machine use python -m adapters.local_runtime --run straight-line-depreciation with JSON on stdin. The returned status is authoritative. Never claim a call, booking, email, payment, external API operation or ledger posting occurred; this skill produces local calculations or draft contracts only.
