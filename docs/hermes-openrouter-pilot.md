# Integration pilot (review only)

Depends on the registry-v1 branch. No live keys, paid calls, model calls or remote tool service are needed for tests. On Windows use a dedicated Python environment, clone an approved branch, build the local SQLite registry, point Hermes Agent at the reviewed local adapter, and restart Hermes. For Windows paths use absolute forward-slash paths in YAML. Create or edit your local Hermes config only after backup.

```yaml
mcp_servers:
  banglaclaw:
    command: "C:/path/to/python.exe"
    args: ["-m", "adapters.hermes_registry", "--db", "C:/path/to/skill-registry.sqlite3"]
    env:
      PYTHONPATH: "C:/path/to/banglaclaw-cloud"
```

Hermes may run inside WSL: use the Linux interpreter and Linux paths in that case. Start with a query like "Search BanglaClaw for bank reconciliation candidates." The adapter offers exactly one read-only metadata search tool, never runs skills, and does not expose their body. Metadata is still untrusted content. This is a minimal 2025-06-18 stdio pilot tested against mocked protocol messages, not a certified MCP server or live Hermes compatibility test. Future work: use an audited SDK, protocol lifecycle/conformance tests and local user permissions.

Existing backend OpenRouter staging settings: BANGLACLAW_BASE_URL=https://openrouter.ai/api/v1, BANGLACLAW_MODEL=provider/model, OPENAI_API_KEY set via encrypted host secrets. Confirm the key setting with the existing runtime and choose a currently available model. Run python -m adapters.openrouter_config to validate config shape offline. It will not verify key authenticity, model access, ability to use tools, or billing. Set provider credit limit, obtain approval for a small staging request, and verify Bangla response/usage before enabling production.

References: https://github.com/NousResearch/hermes-agent/blob/main/skills/autonomous-ai-agents/hermes-agent/references/native-mcp.md ; https://modelcontextprotocol.io/specification/2025-06-18/basic/transports ; https://openrouter.ai/docs/api_reference/authentication
