---
name: moneyprinterturbo-video
description: Bangla-first MoneyPrinterTurbo video workflow for creating a narrated MP4 from a topic or script, including reels, educational, marketing and social videos. Use when asked for ভিডিও তৈরি, রিল, shorts, or MoneyPrinterTurbo.
triggers:
  - MoneyPrinterTurbo
  - make a video
  - generate video
  - video from script
  - YouTube Shorts
  - ভিডিও তৈরি
  - রিল তৈরি
  - বাংলা ভিডিও
metadata:
  upstream: https://github.com/harry0703/MoneyPrinterTurbo
  upstream_version: "1.3.2"
  upstream_commit: "5b2e32d0079b566149be7f739900f2526d9436e8"
  license: MIT
---

# MoneyPrinterTurbo for BanglaClaw

## Runtime boundary (mandatory)

The upstream helper supports Windows and macOS with uv and Python 3.11. The default BanglaClaw Cloud backend (Linux Docker on Render) currently has no approved video execution/worker or file delivery tool. This skill does not create those capabilities. Never try to bypass the tool allowlist, download/execute code in cloud chat, invent a local path or claim an MP4 was produced without a verified result. If there is no connected compatible worker, explain that rendering is not connected and offer a ready-to-render script and video brief instead. Do not ask for credentials in public chat.

## Video request

- Match the user's language. For Bangla/Banglish requests prefer Bangla narration and captions; for English use English; follow an explicitly requested language.
- Default to one vertical 9:16 video with Pexels footage, subtitles, and existing licensed background music; no paid media services by default. For other formats, use the specified aspect ratio. Use user-provided script unchanged unless asked to edit it.
- Determine the topic, intended duration and platform; use reasonable defaults instead of unnecessary questions.
- Only use footage/music with appropriate reuse rights. Do not automatically publish content or spend money.

## Execution on a separately authorized compatible worker

The adjacent mpt_agent.py is adapted from the pinned upstream revision; it installs the corresponding project archive on first run and reuses an existing valid project if present. Keep credentials in local secure configuration or environment. Use a dedicated worker account and private output directory. Do not run concurrently.

Run from this skill directory with uv, using an argument array (not interpolation into a shell). Example for a Bangla short (voice identifier is a candidate and must be validated against the installed provider; choose a supported Bangla voice and font if unavailable):

```text
uv run --no-project --python 3.11 python mpt_agent.py --subject "বাংলায় একটি শিক্ষামূলক ভিডিও" -- --video-language bn-BD --video-source pexels --video-aspect 9:16 --video-count 1 --voice-name bn-BD-NabanitaNeural-Female --subtitle-enabled --bgm-type random
```

For user-written scripts, pass the script value separately via --video-script after the separator. For English set language en-US and an appropriate verified English voice. Confirm the worker supports Bangla Unicode script, voice and Bengali font rendering before claiming readiness. Check CLI help for unfamiliar options. Use the worker's secure execution tooling with at least 20 minutes of allowable runtime, following completion rather than repeated shell polling.

- Exit 0: use MPT_RESULT / VIDEO_FILE; only deliver the actual verified video via an available private file-delivery mechanism. Do not fabricate a download URL.
- Exit 10: collect only missing configuration names through a secure administrator-side channel; common requirements are a supported LLM endpoint/model/key and Pexels API key. Never show secret values or full config.toml. Where configured, reuse existing credentials. No credentials in git.
- Exit 1: summarize a sanitized error and retry once only for a recoverable issue. Never disclose secrets from logs.
- Never add any charge-confirmation flag without explicit approval of the specific provider and cost/credit use. If a paid service or credit charge is required, stop and explain before proceeding.

## Provenance

Based on Harry's MoneyPrinterTurbo skill v1.3.2, MIT license. The helper's archive URL is pinned for reproducibility. See LICENSE and INTEGRATION.md for attribution and limitations. This is an integration of instructions and a local helper, not a deployed video worker.
