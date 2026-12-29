# Skill Factory pilot — quarantined generation

This is a local, dependency-free generator layered on registry v1. It accepts an explicit JSON specification for each original candidate, limits batches to 100, validates fields and names, checks exact name/normalized-body duplicates against the active corpus, and produces a hash-backed review report. By default it writes nothing; with --stage it creates a new isolated directory, never overwriting existing batches or writing into skills/. No LLM/API call, installation, tool invocation, or autonomous publication takes place. The generated content remains untrusted and unreviewed. Exact checks do not establish semantic uniqueness or licensing rights.

From repo root:
```sh
python -m factory.candidates --specs factory/pilot-specs.json
python -m factory.candidates --specs factory/pilot-specs.json --stage quarantine-pilot
python -m unittest discover -s tests -v
```

Review generated hashes, identity, usefulness, domain overlap, rights, required inputs, expected outputs, permission claims, test fixtures and security before separately proposing promotion. No promote command exists. The checked-in pilot candidates live outside skills/ and are not available to production chat. Never load them into an execution runtime without approved review and a separate PR. Future work: structured test evidence and signed manifests, model-assisted generation with explicit spend limits, semantic deduplication, approved source adapters, and an atomic acquisition ledger.
