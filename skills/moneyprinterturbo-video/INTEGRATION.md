# MoneyPrinterTurbo integration

Source: https://github.com/harry0703/MoneyPrinterTurbo/tree/5b2e32d0079b566149be7f739900f2526d9436e8/docs/skill

- Upstream SKILL.md blob: 343c7aaab70053aca2c685baf68cc9ad837a9e7b
- Upstream mpt_agent.py blob: c3c91830293433d1e23ae40811952a84c0a17e21
- License: MIT (see LICENSE).
- Imported helper change: pin the downloaded source archive to the upstream commit above instead of the main branch. Existing local MoneyPrinterTurbo installations may be reused; their version is not automatically verified.
- Adapted skill: switches Chinese-first defaults to request-language defaults, preserves the stock-video workflow, recognizes Bangla triggers, and guards credentials, paid generation and file delivery.

## Deployment status

The skill directory is included by the current Dockerfile and is under the configured skills directory. The Linux cloud runtime currently only permits calculator, current_datetime, search_knowledge, remember, recall, and forget. The helper must run on a separate authorized Windows/macOS worker. No terminal, paid API, credentials, worker connection, or public video endpoint is enabled by this change.

## Worker acceptance checklist

1. Install uv securely on the authorized Windows/macOS host; configure its supported LLM and stock footage provider using local environment or config.
2. Validate the pinned project and dependency installation in an isolated environment; run the local helper for a short Bangla video.
3. Confirm Bengali TTS, font shaping and subtitles; test English, 9:16 and 16:9.
4. Verify successful MP4 creation, nonzero file size, playable audio and video, and local artifact path; test missing credentials and failure behavior.
5. Only after an authenticated constrained job interface, job limits, secure output delivery, and approval controls are implemented should cloud chat call a worker. Do not enable generic shell execution.
6. Never commit actual credentials or output media; retain the license when redistributing.

No live video or worker test is claimed by this import.
