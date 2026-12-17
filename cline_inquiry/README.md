# Cline Open-Source Coding Agent Investigation

## Verdict

**Not adopted by us.** Customised dsh is used instead; Cline may be re-evaluated if pinned-model enforcement becomes available.

Cline is an Apache 2.0 open-source agent with a complete product line (CLI/VS Code/JetBrains/Desktop/SDK); its CLI headless mode (NDJSON, hard timeout, retry limit, isolated data-dir) fits our dispatch model; it natively supports OpenAI-compatible endpoints and could theoretically connect to the NVIDIA free pool; **however, one-shot mode does not request approval by default (auto-approval configuration), and while a model can be specified, there is no native enforcement that prevents switching away from the specified model**. Replit announced its acquisition of Cline on 2026-12-16 and stated Cline will remain open source under Apache 2.0 (official announcement: https://replit.com/news/replit-acquires-cline).

---

## Evidence

- **Licence**: Apache 2.0
- **Latest version**: v4.1.30, released on 2026-12-16T20:55:44Z (the day of the acquisition announcement)
- **Downloads**: 15 million downloads (officially described as "millions of developers")
- **Licence source**: https://github.com/cline/cline/blob/main/LICENSE

- **Product line**:
  - CLI: `npm i -g cline`
  - VS Code extension: marketplace id `saoudrizwan.claude-dev`
  - JetBrains plugin: exists, but is not open source
  - Desktop App: macOS/Windows (Tauri shell + Bun sidecar + Next.js UI)
  - SDK: `@cline/sdk`


---

## Guardrails

- **Licence guardrails**: Apache 2.0 permits commercial use, modification, and distribution; however, the copyright notice and licence terms must be retained
- **Installation security**: Installation comes from the official npm page (`https://cline.bot/cli`); the package source must be verified
- **Execution privacy**: Data is stored in the local `data-dir`, which can be set to an isolated directory; `.clinerules` rule files are supported to restrict behaviour
- **Model control**: The CLI supports `-P`/`-m`/`-k` to specify the provider/model; OpenAI-compatible endpoints are supported. A model can be specified, but there is no native enforcement preventing a switch away from it, which does not meet our pinned-model dispatch policy

---

## Install

1. Verify the Node.js environment (18+ recommended)
2. Install the CLI globally: `npm i -g cline` or `brew install cline`
3. Verify the installation: `cline --version`
4. Configure the model provider: `cline auth` interactive configuration
5. Specify the model (if needed): `cline auth --provider openai-native --modelid <model> --baseurl <endpoint>`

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

## Sources
- https://github.com/cline/cline
- https://replit.com/news/replit-acquires-cline
