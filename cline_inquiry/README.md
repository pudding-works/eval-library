# Cline Open-Source Coding Agent Investigation

## Verdict

**Defer → conditional sandbox testing.** Do not immediately replace any existing harness; recommend listing Cline as the "second substitute candidate", while Freehand remains the first substitute. The conditions for overturning this verdict are in Section 4.

Cline is an Apache 2.0 open-source agent with a complete product line (CLI/VS Code/JetBrains/Desktop/SDK); its CLI headless mode (NDJSON, hard timeout, retry limit, isolated data-dir) fits the our dispatch model; it natively supports OpenAI-compatible endpoints and could theoretically connect to the NVIDIA free pool; **however, one-shot mode does not request approval by default (auto-approval configuration), subagents have approval-bypass paths, there is no native model-pinning enforcement mechanism, and hosted services are being reduced following the Replit acquisition**—it must first pass controlled sandbox comparison testing before it can be considered for adoption.

---

## Evidence

- **Licence**: Apache 2.0
- **Latest version**: v4.1.30, released on 2026-12-16T20:55:44Z (the day of the acquisition announcement)
- **Downloads**: 15 million downloads (officially described as "millions of developers")
- **Licence Sources**: GitHub LICENSE file

- **Product line**:
  - CLI: `npm i -g cline`
  - VS Code extension: marketplace id `saoudrizwan.claude-dev`
  - JetBrains plugin: exists, but is not open source
  - Desktop App: macOS/Windows (Tauri shell + Bun sidecar + Next.js UI)
  - SDK: `@cline/sdk`

- **Licence Sources**: `local audit copy (not published)` lines 22-24 verified the licence

---

## Guardrails

- **Licence guardrails**: Apache 2.0 permits commercial use, modification, and distribution; however, the copyright notice and licence terms must be retained
- **Installation security**: Installation comes from the official npm page (`https://cline.bot/cli`); the package source must be verified
- **Execution privacy**: Data is stored in the local `data-dir`, which can be set to an isolated directory; `.clinerules` rule files are supported to restrict behaviour
- **Model control**: The CLI supports `-P`/`-m`/`-k` to specify the provider/model/API key; OpenAI-compatible endpoints are supported, allowing models to be pinned

---

## Install

1. Verify the Node.js environment (18+ recommended)
2. Install the CLI globally: `npm i -g cline` or `brew install cline`
3. Verify the installation: `cline --version`
4. Configure the model provider: `cline auth` interactive configuration
5. Pin the model (if needed): `cline auth --provider openai-native --modelid <model> --baseurl <endpoint>`

---

## Scores

| Metric | Score |
|------|------|
| Installation difficulty | 2 |
| Licence risk | 1 |
| Feature completeness | 5 |
| Community activity | 5 |
| Maintenance frequency | 5 |

---

## By model

- **Model**: Qianwen (qwen/qwen4-35b-a3b)
- **Date**: 2026-12-17

---

## Date

2026-12-17
