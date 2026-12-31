# BanglaClaw Cloud

Private cloud workspace for a Bangla-first AI assistant.

## Architecture

- **Netlify** hosts the browser interface and a server-side proxy.
- **BanglaClaw backend** runs as a persistent Docker service on Render, Railway, Fly.io, or a VPS.
- **Hosted model provider** supplies the model API. Ollama on a personal computer is not used in production.
- **GitHub** stores source and skills. Secrets are never committed.

## Layout

```text
web/                       Netlify-hosted chat interface
netlify/functions/         Secure browser-to-backend proxy
backend/                   BanglaClaw container definition
skills/daily-planner/      Example Bangla skill
netlify.toml               Netlify configuration
.env.example               Required variable names
```

## Deploy the backend

Deploy this repository as a Docker service using `backend/Dockerfile`.

Configure the backend host with:

```text
BANGLACLAW_BASE_URL=https://your-openai-compatible-provider/v1
BANGLACLAW_MODEL=your-model-name
OPENAI_API_KEY=your-provider-key
PORT=3000
```

Use the key variable required by your provider. Never commit a real key.

## Deploy on Netlify

Import this private repository into Netlify. It reads `netlify.toml` automatically.

Configure these Netlify variables:

```text
BANGLACLAW_API_URL=https://YOUR-BACKEND.example
BANGLACLAW_API_KEY=the-backend-client-key
```

The backend key remains inside the Netlify Function and is never returned to the browser.

## Skills

Store each reviewed skill at `skills/<skill-name>/SKILL.md`. Skills provide instructions; actual capabilities also require corresponding backend tools or MCP servers.

### Upstream skills

BanglaClaw can import the skill definitions published by [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates). Each imported skill is stored as a separate `skills/upstream-*/SKILL.md`; its category and source are recorded in `third-party/claude-code-templates-skills.json`.

To import the next reviewed batch from a local upstream checkout, run:

```sh
python3 scripts/import_upstream_skills.py --source-dir /path/to/claude-code-templates --limit 100
```

The importer validates BanglaClaw's skill metadata, preserves source attribution, avoids name collisions, and does not overwrite local skills. It enforces a hard limit of 100 new skills per UTC day across repeated runs. The scheduled **Daily upstream skill sync** workflow opens a pull request for each batch; it never merges automatically. The full eligible queue rolls out as reviewed batches. Explicitly proprietary content, entries with unavailable or unrecognized separate terms, and catalog entries without skill content are recorded but not copied. Review each imported skill before merging because upstream instructions may require tools or integrations that are not configured in this deployment.

The importer mirrors the core `SKILL.md` instructions and any root license file available in the upstream checkout; it does not mirror auxiliary scripts, references, or other assets. Skills that depend on those files or on tools not configured here may need adaptation before they are useful in production.

To preview the next eligible batch locally, run `python3 scripts/import_upstream_skills.py --limit 100 --dry-run`.

## Security

- Keep this repository private.
- Never commit `.env`, credentials, tokens, or service-account files.
- Review third-party skills before installing them.
- Keep consequential tools behind explicit approval.
- Rotate any exposed credential immediately.

## Local-free workflow

Source management can happen through GitHub. Netlify and the backend host build from this repository, so no permanent project folder is required on a personal computer.

## Local universal skill runtime (staging)

See [offline integration and release checklist](docs/local-universal-agent.md).
The no-cost standard-library runtime supports 30 allowlisted skills (including
five existing deterministic pilots). It is available through an offline CLI and
MCP stdio. The staged container configuration includes the local MCP server;
verify the installed gateway's config and tool naming before deploying.
Xero and QuickBooks export analysis is supported without an account connection.
Voice communication is draft/simulation only; optional local speech synthesis
uses an installed eSpeak NG binary. No external API or telephone call is made.

## PhotoCraft local image skills

Ten PhotoCraft skills are available as local execution plans, with optional
operator-run CLI editing and separate native MCP setup. See
[PhotoCraft integration](docs/photocraft-integration.md). No binary or paid
service is bundled, and the cloud runtime cannot execute the external editor.

### Firecrawl, MinerU and Hermes catalogs (staging)

The local MCP runtime includes catalog discovery and operator-reviewed plans for
Firecrawl Local/Cloud, **MinerU** document parsing and OCR (by the MinerU Team),
and Hermes Agent configuration. See [external skill catalogs](docs/external-skill-catalogs.md)
for provenance, license terms, limits, examples and staging requirements. No
external software installation, document upload, live cloud request or paid call
is performed by these handlers.

### Defensive security review (staging)

Six original offline review skills cover authorization record completeness,
findings triage, control gaps, remediation tracking, human evidence review and
management summaries. See [defensive security review](docs/defensive-security.md).
No autonomous attack or scanner integration is included.

### Create agents inside Bangla Claw

Ask for a specialist or a multi-skill agent. The native `agent-create`,
`agent-test` and `agent-run` skills share the same local runtime as
[Agent Studio](docs/agent-studio.md). Run `python -m studio` to build, test,
save and export a scoped browser app with Python 3.10+.
