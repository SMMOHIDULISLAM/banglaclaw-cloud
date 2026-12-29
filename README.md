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

### Xero and QuickBooks

The `xero-accounting` and `quickbooks-accounting` skills provide Bangla-first workflow guidance for small businesses through complex, multi-entity organizations. Product editions, features and tax rules vary by country and change over time; confirm the organization's region and exact edition before relying on an edition-specific feature.

Live access is opt-in through an external OAuth-enabled MCP connector. The example Xero and QuickBooks servers in `backend/banglaclaw.yaml` are disabled and use reserved `.invalid` URLs; replace each URL with a trusted connector endpoint, enable only after review, and set its bearer token in the backend host's secret manager. Allowlist only the exact read/write tools required after reviewing the connector's tool schemas and OAuth scopes; broad provider wildcards are intentionally not enabled. The connector must manage provider OAuth, token refresh, organization scoping and audit logs. BanglaClaw's current MCP config does not implement Xero/Intuit OAuth or per-user authorization itself. Never enable an untrusted connector, share provider credentials in chat, or post/update a live record without approval of the exact change.

## Security

- Keep this repository private.
- Never commit `.env`, credentials, tokens, or service-account files.
- Review third-party skills before installing them.
- Keep consequential tools behind explicit approval.
- Rotate any exposed credential immediately.

## Local-free workflow

Source management can happen through GitHub. Netlify and the backend host build from this repository, so no permanent project folder is required on a personal computer.
