# External skill catalogs — Firecrawl, MinerU and Hermes

## Inventory and license review

- [Firecrawl official skill catalog](https://github.com/firecrawl/skills): 290 definitions (13 core, five build, 19 workflow and 253 Alexandria) and their supporting files, 315 upstream files total. Source and ISC license are preserved in `third-party/firecrawl-catalog`; the manifest pins the revision and the Git blob of every upstream file. The source catalog is not an auto-loaded agent instruction directory. The Firecrawl engine is not bundled; its separate AGPL and other component licenses are not replaced by the catalog ISC license.
- [MinerU](https://github.com/opendatalab/MinerU) by the MinerU Team is the intended local-first document parsing and OCR provider. Its original skill and license are in `third-party/mineru`, including the Apache 2.0 text referenced by the project's additional license terms. No models or engine are bundled. Its additional commercial-use thresholds and prominent attribution requirement apply; review those terms before deployment.
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) by Nous Research: index of 185 bundled and optional definitions (43 bundled, 142 optional), each with pinned path and blob SHA. Only the index and repository MIT notice are retained, not the skill instructions, assets or engines. Review individual skill licensing and credentials before acquisition.

## Use from the existing MCP server

The nine allowlisted local entry points work through `python -m adapters.local_runtime --run NAME`, with JSON supplied on stdin, or through the existing `run_local_skill` MCP tool.

| Handler | Purpose |
|---|---|
| external-catalog-search | Search/paginate 475 Firecrawl and Hermes references (max 50 per page). |
| external-catalog-detail | Look up an exact namespaced ID and source provenance. |
| firecrawl-local-scrape | Prepare a local scrape command. |
| firecrawl-local-map | Prepare a local map command. |
| firecrawl-local-crawl | Prepare a crawl plan capped at 25 pages. |
| firecrawl-local-batch | Prepare up to 10 individual local scrapes. |
| firecrawl-cloud-plan | Preview search, scrape, crawl, map, batch, agent, interact, monitor, parse, research/developer index or Alexandria requests with cost review. |
| mineru | Prepare local conversion, document reading, cached reading, search or server-status requests. |
| hermes-local-setup | Prepare the existing stdio MCP configuration or diagnostic guidance. |

Examples (PowerShell):

```powershell
'{"provider":"firecrawl","query":"research","limit":10}' | python -m adapters.local_runtime --run external-catalog-search
'{"url":"https://firecrawl.dev"}' | python -m adapters.local_runtime --run firecrawl-local-scrape
'{"operation":"convert","input":"report.pdf","output":"report.md","tier":"basic","pages":"1-3"}' | python -m adapters.local_runtime --run mineru
'{"operation":"mcp"}' | python -m adapters.local_runtime --run hermes-local-setup
```

All external commands are **operator-reviewed plans only**: no package installation, document upload, credential migration, signing in, network call or service charges. Install upstream software separately if desired; confirm local settings and output files, and quote/check original page or block evidence. Firecrawl plans disable cloud fallback; URL syntax validation is not SSRF prevention. Cloud, provider, interaction and paid operations need explicit review and independent staging tests. Hermes MCP configuration needs testing against a real installed Hermes client. The archive is never blindly executed.

Verification: `python -m unittest discover -s tests -v` and `node --test tests/test_chat.mjs` (offline, with mock gateways).
