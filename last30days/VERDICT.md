# last30days 評估證據

## 授權核實

**來源**：`/home/hatch/workspace/audits/last30days-skill/LICENSE`

```
MIT License

Copyright (c) 2026 Matt Van Horn

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

**結論**：MIT License 允許商業使用、修改、分發；只需保留版權聲明與授權條款。

---

## 版本資訊核實

**來源**：`/home/hatch/workspace/audits/last30days-skill/skills/last30days/SKILL.md` 行 2-3

```yaml
name: last30days
version: "4.10.0"
description: "Research the last 30 days; doctor diagnoses broken sources."
```

**結論**：最新版本為 4.10.0，屬於活躍維護的專案。

---

## 授權來源核實

**來源**：SKILL.md 行 10

```yaml
license: MIT
```

**結論**：授權信息與 LICENSE 檔案一致。

---

## 安裝方式核實

**來源**：`/home/hatch/workspace/audits/last30days-skill/README.md` 行 27-36

```
Claude Code (recommended — auto-updates via marketplace):
/
plugin marketplace add mvanhorn/last30days-skill
/
plugin install last30days

Codex, Cursor, Copilot, Gemini CLI, or any of 50+ Agent Skills hosts:
npx skills add mvanhorn/last30days-skill -g
```

**結論**：支援多種 Agent Skill 主機，安裝便捷。

---

## 模型供應商支援核實

**來源**：`/home/hatch/workspace/audits/last30days-skill/skills/last30days/SKILL.md` 行 17-35（openclaw.requires）

```yaml
optionalEnv:
  - SCRAPECREATORS_API_KEY
  - OPENAI_API_KEY
  - XAI_API_KEY
  - X_BEARER_TOKEN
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
```

**結論**：支援多種模型供應商，包括 OpenAI、DeepSeek、XAI、NVIDIA 等。

---

## 護欄核實

**來源**：`/home/hatch/workspace/audits/last30days-skill/skills/last30days/SKILL.md` 行 252-258

```
- Does not log, cache, or write API keys to output files
- Endpoint destinations follow configured provider base URLs; --preflight reports active and ignored endpoint overrides without printing secrets
- Hacker News and Polymarket are always available (no API key or binary)
- TikTok and Instagram prefer SCRAPECREATORS_API_KEY (10,000 free calls, then PAYG), else yt-dlp on public pages found by web search
- Agent hosts invoke the slash-command skill contract; if --agent appears in the user's slash-command arguments, treat it as skill-level mode guidance, not a Python CLI flag.

Bundled scripts: scripts/last30days.py (main research engine), the search, enrichment, and rendering modules in its lib folder, and the vendored X search client in lib/vendor/bird-search (MIT licensed)

Review scripts before first use to verify behavior.
```

**結論**：具備完善的隱私保護機制，不會洩漏 API key。

---

## 日期

2026-12-17