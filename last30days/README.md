# last30days 社群搜索與研究技能評估

## 結論

**建議採納。** last30days 是功能最完整、授權清晰的 AI Agent 技能，支援 Reddit、X、YouTube、TikTok 等 20+ 社群平台，並提供深度研究能力。其 MIT 授權與活躍的開源社群使其成為優質選擇。

---

## 證據

- **授權**：MIT License
- **最新版本**：4.10.0
- **下載量**：GitHub Trending #1 Repository Of The Day；Trendshift 排名榜顯示持續活躍
- **授權來源**：`/home/hatch/workspace/audits/last30days-skill/LICENSE` 檔案核實

- **發行渠道**：
  - GitHub：`mvanhorn/last30days-skill`
  - 安裝方式：`npx skills add mvanhorn/last30days-skill -g`
  - Marketplace：`/plugin marketplace add mvanhorn/last30days-skill`

- **授權來源**：`/home/hatch/workspace/audits/last30days-skill/skills/last30days/SKILL.md` 行 10 核實 MIT 授權

---

## 護欄

- **授權護欄**：MIT 允許商業使用、修改、分發；只需保留版權聲明與授權條款
- **安裝安全**：安裝來自 GitHub 官方倉庫；支援多種 Agent Skill 主機（Claude Code、Cursor、Copilot 等）
- **執行隱私**：資料庫儲存本機，支援 `-P`/`-m`/`-k` 指定模型與 API key；不攪車金鑰到輸出檔
- **模型控制**：支援多供應商（OpenAI、DeepSeek、XAI、NVIDIA 等）；CLI 提供 `-P`/`-m`/`-k` 釘模型入口

---

## 安裝步驟

1. 確保 Python 3.12+ 環境
2. 安裝 Node.js：`brew install node`（macOS）或對應平台安裝
3. 安裝技能：`npx skills add mvanhorn/last30days-skill -g`
4. 或使用 marketplace：`/plugin marketplace add mvanhorn/last30days-skill`
5. 首次執行：`/last30days <topic>`，按提示完成設定
6. （可選）安裝 Chrome：`last30days setup` 自動安裝瀏覽器

---

## 評價欄

| 指標 | 評分 |
|------|------|
| 安裝難度 | 3 |
| 授權風險 | 1 |
| 功能完整性 | 5 |
| 社群活躍度 | 5 |
| 維護頻率 | 5 |

---

## 署名模型

- **模型**：千問（qwen/qwen4-35b-a3b）
- **日期**：2026-12-17

---

## 日期

2026-12-17
## 來源
- https://github.com
