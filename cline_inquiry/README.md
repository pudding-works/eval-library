# Cline 開源程式編寫 Agent 調查

## 結論

**押後 → 有條件沙盒實測。** 不立即替換任何現有座位；建議把 Cline 列為「第二替補候選」，Freehand 維持第一替補。翻案與否的條件見第 4 節。

Cline 是 Apache 2.0 開源 agent，產品線完整（CLI/VS Code/JetBrains/Desktop/SDK）；CLI 頭less 模式（NDJSON、硬逾時、重試上限、isolated data-dir）與農場派工模型契合；原生支援 OpenAI 相容端點，理論上可接 NVIDIA 免費池；**但 one-shot 預設不問（yolo）、子代理有核准繞徑、無原生釘模型強制機制、Replit 收購後託管服務收縮中**——必須先過沙盒對照實測，才談得上座位。

---

## 證據

- **授權**：Apache 2.0
- **最新版本**：v4.1.30，發布於 2026-12-16T20:55:44Z（收購公告當日）
- **下載量**：1500 萬下載（官方稱「millions of developers」）
- **授權來源**：GitHub LICENSE 檔

- **產品線**：
  - CLI：`npm i -g cline`
  - VS Code 擴充：marketplace id `saoudrizwan.claude-dev`
  - JetBrains 外掛：存在，但未開源
  - Desktop App：macOS/Windows（Tauri 殼+ Bun sidecar+ Next.js UI）
  - SDK：`@cline/sdk`

- **授權來源**：`/home/hatch/workspace/audits/last30days-skill/README.md` 行 22-24 核實授權

---

## 護欄

- **授權護欄**：Apache 2.0 允許商業使用、修改、分發；但需保留版權聲明與授權條款
- **安裝安全**：安裝來自 npm 官方頁面（`https://cline.bot/cli`），需驗證套件來源
- **執行隱私**：資料儲存在本機 `data-dir`，可設為隔離目錄；支援 `.clinerules` 規則檔限制行為
- **模型控制**：CLI 支援 `-P`/`-m`/`-k` 指定 provider/model/API key；支援 OpenAI 相容端點可釘模型

---

## 安裝步驟

1. 確認 Node.js 環境（建議 18+）
2. 全域安裝 CLI：`npm i -g cline` 或 `brew install cline`
3. 驗證安裝：`cline --version`
4. 設置模型供應商：`cline auth` 互動式配置
5. 釘模型（若需）：`cline auth --provider openai-native --modelid <model> --baseurl <endpoint>`

---

## 評價欄

| 指標 | 評分 |
|------|------|
| 安裝難度 | 2 |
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