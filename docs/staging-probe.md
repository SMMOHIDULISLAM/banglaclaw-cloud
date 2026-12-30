# Repeatable staging probe

The default probe is offline. Build the registry, then run:
```sh
python -m registry.catalog --db skill-registry.sqlite3 build
python -m adapters.staging_probe --db skill-registry.sqlite3
```
This verifies the actual local MCP stdio subprocess handshake, tool listing and metadata search. It also detects whether the Hermes CLI and an environment key are available, but is not a live Hermes test. Follow docs/hermes-openrouter-pilot.md to configure the installed Hermes client, then ask it to search for a bank skill; inspect its tool trace and verify the candidate status, not execution.

For an explicitly authorized one-request synthetic smoke test, first set a provider key with a budget cap in the local environment, review free model availability and provider terms, then run:
```sh
python -m adapters.staging_probe --db skill-registry.sqlite3 --live-free-openrouter
```
It requests only openrouter/free, one synthetic prompt, 16 maximum output tokens, no retries or redirects. No key or full response is printed. Availability and provider charges must be verified by the owner; no paid model fallback is implemented. Do not commit keys, use real banking/customer records, or run the live option without permission. This is separate from validating the production BanglaClaw engine.
