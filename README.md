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

## Security

- Keep this repository private.
- Never commit `.env`, credentials, tokens, or service-account files.
- Review third-party skills before installing them.
- Keep consequential tools behind explicit approval.
- Rotate any exposed credential immediately.

## Local-free workflow

Source management can happen through GitHub. Netlify and the backend host build from this repository, so no permanent project folder is required on a personal computer.
