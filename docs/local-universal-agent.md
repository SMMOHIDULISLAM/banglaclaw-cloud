# Bangla Claw universal runtime — staging release

## Architecture and free operation

Browser -> authenticated Netlify gateway -> existing BanglaClaw model runtime
-> allowlisted local MCP server -> deterministic Python handlers.
Hermes can run the same MCP stdio server directly. Registry discovery remains
quarantined. Only names explicitly implemented by the local runtime may execute.
Existing chat still requires a provider account; the local CLI requires only
Python 3.10+ and never contacts a network, so it avoids model and API charges.

## Run locally

From the repository root:

```sh
python -m adapters.local_runtime --list
python -m unittest discover -s tests -v
node --test tests/test_chat.mjs
python -m registry.catalog --db /tmp/skill-registry.sqlite3 build
```

For Windows PowerShell, accounting sample (all figures fictional):

```powershell
'{"currency":"BDT","statement_balance":"100","book_balance":"100","deposits_in_transit":"5","outstanding_checks":"10","unrecorded_bank_charges":"5"}' | python -m adapters.local_runtime --run bank-reconciliation
```

For local speech (first install eSpeak NG using your OS package manager):
```sh
python -m adapters.local_speech bn greeting.wav "স্বাগতম। আমি একটি AI সহকারী।"
```
Voice quality and Bangla support depend on installed voices; no actual phone
calls, ASR or SIP sessions are provided. A generated WAV is not a call recording.

## Accounting integration

Xero and Intuit QuickBooks live connectors in the earlier PR target reserved
.invalid addresses and were disabled. This branch omits the nonfunctional placeholders from the active config and leaves live access disabled.
It adds real local numerical workflows and a CSV mapping import. Example payload:

```json
{
  "provider": "quickbooks",
  "mapping": {
    "id": "Journal", "account": "Account", "debit": "Debit",
    "credit": "Credit", "currency": "Currency", "date": "Date"
  },
  "csv": "Journal,Account,Debit,Credit,Currency,Date\nJ1,Cash,100,,BDT,2026-01-01\nJ1,Revenue,,100,BDT,2026-01-01"
}
```
Pipe that JSON to `python -m adapters.local_runtime --run accounting-export-import`.
Use a normalized export with one entity and period, ISO dates and plain decimal
amounts, no thousands separators. No automatic arbitrary-export layout detection,
FX, tax computation, double-entry posting or cloud synchronization. Debit and credit
must balance within each journal ID/date/currency. Review results before use.
The current cloud is a single shared workspace, not a tenant-safe accounting app.
Live integration requires provider app registration, OAuth consent, tenant-specific
token vault and organization mapping, minimum scopes, refresh/revocation handling,
sandbox/failure testing and specific write approvals. Do not put credentials in chat.
Provider subscription and API terms may charge for access; do not assume free.

## Hermes / MCP

Configure a local stdio MCP server with working directory equal to the repository
root, command `python`, args `["-m","adapters.local_runtime","--root","skills"]`.
It exposes:
- list_local_skills: executable/draft catalog, distinct from quarantined metadata.
- run_local_skill: allowlisted skill name and JSON payload.
- search_skills: read-only metadata search.

The Docker config declares a local stdio server with these three exact allowlist
entries. The installed @entrogic-net/cli 1.7.0 gateway must be tested for config
compatibility and tool discovery before production. Existing Netlify authentication
pilot is included; configure a distinct random 32+ character client token and
backend credential before deploying. Never deploy a shared workspace for multiple
untrusted companies. No cloud API invocation is necessary to run the local CLI.

## Communication pack

20 skills: seventeen bounded draft contracts plus call-summary, script detection
and call-budget calculations. The outbound call handler simulates initial dialogue.
The Manus and Cue entries produce request previews only; they neither authenticate
nor call the API. No voice provider, email provider, purchase or telephony service
is configured. External actions require future explicit user approvals, lawful
disclosure/consent, and independent licensing and provider review.

## Development roadmap / release gate

1. Offline regression and MCP subprocess integration (tested).
2. Validate pinned cloud CLI schema and exact names, build the Docker image, verify
   the actual gateway sees local tools; configure separate staging secrets.
3. Test installed Hermes and local speech; add optional local ASR and approved SIP
   sandbox (real PSTN is not inherently free).
4. Register approved accounting developer apps, implement isolated OAuth/read scopes
   in a tenant-safe deployment; test provider sandbox. No production writes.
5. Add external provider integrations only with written permission and cost caps.
6. Review PR, resolve overlapping older PRs, run full integration and security tests,
   authorize merge and then explicitly verify deployment. No claim of production
   release until successful staging/production checks.

## References

- Manus API v2: https://open.manus.ai/docs/v2/introduction
- Agent API: https://open.manus.ai/docs/v2/agents-overview
- Cue terms: https://cue.im/terms
- Cue help: https://help.cue.im/
- OpenAI SIP reference (optional paid infrastructure): https://developers.openai.com/api/docs/guides/voice-sip
- Xero developer portal: https://developer.xero.com/
- Intuit developer portal: https://developer.intuit.com/
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
- Hermes MCP: refer to the existing Hermes pilot documentation.

## Limits

Local tests use synthetic records and no credentials. Runtime MCP handshake was
tested directly on a subprocess, not through the pinned cloud runtime or installed
Hermes. The optional speech executable is not installed in the local test environment.
The registry continues to classify discovered instructions as quarantined; it is not
proof that every repository skill can execute. No paid calls, real accounts, production
deployment or public release were authorized or performed by these tests.
