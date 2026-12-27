---
name: last30days
version: "3.21.1"
description: "Research what people actually say about any topic in the last 30 days. Pulls posts and engagement from Reddit, X, YouTube, TikTok, Hacker News, Polymarket, GitHub, and the web. Includes a doctor health check to diagnose broken or missing sources."
argument-hint: 'last30days nvidia earnings reaction | last30days AI video tools | last30days what users want in react'
allowed-tools: Bash, Read, Write, AskUserQuestion, WebSearch
homepage: https://github.com/mvanhorn/last30days-skill
repository: https://github.com/mvanhorn/last30days-skill
author: mvanhorn
license: MIT
user-invocable: true
metadata:
  openclaw:
    emoji: "📰"
    requires:
      env: []
      optionalEnv:
        - SCRAPECREATORS_API_KEY
        - OPENAI_API_KEY
        - XAI_API_KEY
        - OPENROUTER_API_KEY
        - PERPLEXITY_API_KEY
        - PARALLEL_API_KEY
        - BRAVE_API_KEY
        - APIFY_API_TOKEN
        - AUTH_TOKEN
        - CT0
        - BSKY_HANDLE
        - BSKY_APP_PASSWORD
        - TRUTHSOCIAL_TOKEN
        - XIAOHONGSHU_API_BASE
      bins:
        - node
        - python3
    primaryEnv: SCRAPECREATORS_API_KEY
    files:
      - "scripts/*"
    homepage: https://github.com/mvanhorn/last30days-skill
    tags:
      - research
      - deep-research
      - reddit
      - x
      - twitter
      - youtube
      - tiktok
      - instagram
      - linkedin
      - hackernews
      - polymarket
      - digg
      - bluesky
      - truthsocial
      - xiaohongshu
      - rednote
      - trends
      - recency
      - news
      - citations
      - multi-source
      - social-media
      - analysis
      - web-search
      - hiring-signals
      - ai-skill
      - clawhub
---

# Last 30 Days

Research recent community evidence for the user's topic using the bundled engine.
Distinguish retrieved evidence from inference and preserve the requested time range,
sources, output type, and depth.

Read **startup**, **commands**, and **permissions** before the relevant action.
For ordinary research, use **runtime**, **query-resolution**, **query-plan**, and
**execution** in order; then read **output-contract**, **synthesis**, and
**presentation** before delivery. Load **setup**, **agent-comparison**, and
**follow-up** only when their situations apply. Within a reference, follow only
the branch selected by the request and current configuration.

The references contain the original operational details, output contracts, and
checks. References to reading SKILL.md top to bottom mean reading this router and
the applicable references, not loading every operating mode. Resolve scripts,
code-font paths, and SKILL_DIR against this skill's root, not `references/`.

Engine command (set SKILL_DIR to the absolute directory containing this loaded skill):
`"${LAST30DAYS_PYTHON:-python3}" "${SKILL_DIR}/scripts/last30days.py"`.

Keep provider credentials separate. Browser-cookie access requires existing explicit
configuration or consent. Publishing requires explicit opt-in. Do not post or modify
platform content, disclose credentials, or use Codex ChatGPT authentication as an
OpenAI API credential. Preserve the detailed boundaries in **permissions**.

| Situation | Read |
|---|---|
| Before research: install freshness and skill invocation contract | [entrypoint-startup.md](references/entrypoint-startup.md) |
| Before drafting a research response: source and output rules | [entrypoint-output-contract.md](references/entrypoint-output-contract.md) |
| Selecting a command, watchlist, library, or other operating mode | [entrypoint-commands.md](references/entrypoint-commands.md) |
| Before executing research: runtime preflight and configuration | [entrypoint-runtime.md](references/entrypoint-runtime.md) |
| First-run setup or missing provider configuration only | [entrypoint-setup.md](references/entrypoint-setup.md) |
| Parse intent and resolve entities before research | [entrypoint-query-resolution.md](references/entrypoint-query-resolution.md) |
| Agent/report mode or a comparison query only | [entrypoint-agent-comparison.md](references/entrypoint-agent-comparison.md) |
| Resolve communities and prepare the query plan | [entrypoint-query-plan.md](references/entrypoint-query-plan.md) |
| Run research, supplement web results, and combine evidence | [entrypoint-execution.md](references/entrypoint-execution.md) |
| Synthesize findings and format the requested response | [entrypoint-synthesis.md](references/entrypoint-synthesis.md) |
| Before delivery; HTML output only when requested | [entrypoint-presentation.md](references/entrypoint-presentation.md) |
| Responding to follow-up requests or generating additional options | [entrypoint-follow-up.md](references/entrypoint-follow-up.md) |
| Before research or setup: provider, cookie, storage, and publication boundaries | [entrypoint-permissions.md](references/entrypoint-permissions.md) |
