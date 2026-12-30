# Universal Skill Registry v1 — local preview

From the repository root, using Python 3.11+:
```sh
python -m registry.catalog --db skill-registry.sqlite3 build
python -m registry.catalog --db skill-registry.sqlite3 search reconciliation
python -m unittest discover -s tests -v
```

The registry indexes metadata and hashes from existing SKILL.md files, checks name/path consistency, rejects identical normalized bodies and malformed records, and supports bounded parameterized search. All entries are quarantined, not approved for execution. It does not interpret instructions, connect external services, establish license rights, detect semantic duplicates, or modify existing skills. Keep the generated DB local. The existing runtime is unchanged and does not consult this registry yet. Next stages: review evidence, approved manifests, authenticated MCP adapter, API, signed artifact storage, and tenant-aware execution. A new skill is counted as executable only after those gates and conformance tests.
