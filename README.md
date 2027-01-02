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

### Curated AI-agent catalog

The repository includes 1,000 curated AI-agent skills organized into 20 native packs, `skills/bc-pack-01-*/SKILL.md` through `skills/bc-pack-20-*/SKILL.md`, with 50 numbered skills in each pack. They cover reasoning, context engineering, orchestration, tool use, retrieval, data, coding, automation, multimodal work, model efficiency, evaluation, security, multi-agent systems, business operations, communication, professional domains, industry, robotics, collaboration, and governed frontier capabilities.

`skills/ai-agent-skills-index.json` maps every pack to its runtime name, family, catalog range, and file path. Each pack contains its 50 original skill titles and tells the agent how to select and apply an individual capability, with family-specific procedures and safety boundaries. Replies follow the user's language, including Bangla when requested. These definitions do not simulate unavailable integrations: external actions still require the corresponding tools, credentials, validation, and approval controls.

Run `python3 -m unittest discover -s tests -v` to check the complete catalog and the existing upstream importer.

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
