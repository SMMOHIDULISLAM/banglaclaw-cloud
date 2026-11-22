# Security policy

## Secrets

Never commit API keys, access tokens, passwords, private keys, cookies, service-account files, or a populated `.env` file. Store secrets in Netlify and the backend host's encrypted environment-variable settings.

## Skills

Treat third-party skills as code:

1. Read the complete `SKILL.md` and every bundled script.
2. Reject instructions that request credentials, disable safeguards, or transmit unrelated data.
3. Confirm that referenced tools and domains are expected.
4. Pin dependency versions where possible.
5. Add only the minimum permissions needed.

## Incident response

If a secret is exposed, revoke it at the provider immediately, remove it from Git history, rotate dependent credentials, and review service logs.
