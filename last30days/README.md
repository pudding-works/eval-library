# last30days Social Search and Research Skill Evaluation

## Verdict

**Recommended for adoption.** last30days is the most feature-complete AI Agent skill with clear licensing, supports 20+ social platforms including Reddit, X, YouTube, and TikTok, and provides deep research capabilities. Its MIT licence and active open-source community make it a high-quality choice.

---

## Evidence

- **Licence**: MIT License
- **Latest version**: 4.10.0
- **Downloads**: GitHub Trending #1 Repository Of The Day; the Trendshift leaderboard shows continued activity

- **Distribution channels**:
  - GitHub: `mvanhorn/last30days-skill`
  - Installation method: `npx skills add mvanhorn/last30days-skill -g`
  - Marketplace: `/plugin marketplace add mvanhorn/last30days-skill`


---

## Guardrails

- **Licence guardrails**: MIT permits commercial use, modification, and distribution; only the copyright notice and licence terms must be retained
- **Installation security**: Installation comes from the official GitHub repository; supports multiple Agent Skill hosts (Claude Code, Cursor, Copilot, etc.)
- **Execution privacy**: The database is stored locally. Risk: if API keys are present in the environment, summaries may be sent out automatically for reordering; audit the environment and keep keys out before first use. Disable auto-install and the hook, and verify the hook is truly disabled before first run
- **Model control**: Supports multiple providers (OpenAI, DeepSeek, XAI, NVIDIA, etc.); the CLI provides `-P`/`-m`/`-k` model-pinning options

---

## Install

1. Ensure a Python 3.12+ environment
2. Install Node.js: `brew install node` (macOS) or the equivalent installation for your platform
3. Install the skill: `npx skills add mvanhorn/last30days-skill -g`
4. Or use the marketplace: `/plugin marketplace add mvanhorn/last30days-skill`
5. First run: `/last30days <topic>`, and follow the prompts to complete the setup
6. (Optional) Install Chrome: `last30days setup` automatically installs the browser

---

## Scores

| Metric | Score |
|------|------|
| Installation difficulty | 3 |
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
- https://github.com/mvanhorn/last30days-skill
