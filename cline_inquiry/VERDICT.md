# Cline 評估證據

## 授權核實

**來源**：`/home/hatch/workspace/collaboration/meetings/2026-12-17-it-cline/report.md` 行 22

```
| 授權 | Apache 2.0（倉庫 LICENSE 檔直接確認；官方 FAQ 亦重申「Apache 2.0 licensed，原始碼與文件留在 GitHub」） | ✓ 已核實 | GitHub LICENSE；cline.bot FAQ |
```

**結論**：Apache 2.0 允許商業使用、修改、分發；只需保留版權聲明與授權條款，且需提供授權條款的副本。

---

## 版本資訊核實

**來源**：`/home/hatch/workspace/collaboration/meetings/2026-12-17-it-cline/report.md` 行 23

```
| 最新版本 | v4.1.30，發布於 2026-12-16T20:55:44Z（收購公告當日） | ✓ 已核實 | GitHub Releases API |
```

**結論**：最新版本為 v4.1.30，發布於 2026-12-16。

---

## 收購資訊核實

**來源**：`/home/hatch/workspace/collaboration/meetings/2026-12-17-it-cline/report.md` 行 24

```
| 收購 | Replit 收購 Cline，官方公告「Cline is joining Replit!」（2026-12-16） | ✓ 已核實 | cline.bot |
```

**結論**：Cline 於 2026-12-16 被 Replit 收購。

---

## 安裝方式核實

**來源**：`/home/hatch/workspace/collaboration/meetings/2026-12-17-it-cline/report.md` 行 30

```
- **CLI**：`npm i -g cline`；平台二進位經 npm optional dependencies 解析，安裝時不需 Node／Bun／Zig 執行環境；另有 nightly 通道 `cline@nightly`。
```

**結論**：安裝簡單，支援 npm 全域安裝。

---

## 產品線核實

**來源**：`/home/hatch/workspace/collaboration/meetings/2026-12-17-it-cline/report.md` 行 31-35

```
- **VS Code 擴充**：marketplace id `saoudrizwan.claude-dev`（歷史包名，產品名 Cline）。
- **JetBrains 外掛**：存在，但未開源。
- **Desktop App**：macOS／Windows；倉庫有 `apps/examples/desktop-app/`（Tauri 殼＋Bun sidecar＋Next.js UI）。
- **SDK**：`@cline/sdk`；hub-spoke 架構、外掛系統（自訂工具、生命週期鉤子、日誌／稽核／政策強制）、multi-agent teams 指南。
- 倉庫主要結構：`sdk/`、`apps/cli/`、`apps/vscode/`、`apps/examples/desktop-app/`。
```

**結論**：產品線完整，涵蓋 CLI、VS Code、JetBrains、Desktop、SDK。

---

## 模型供應商支援核實

**來源**：`/home/hatch/workspace/collaboration/meetings/2026-12-17-it-cline/report.md` 行 61

```
官方文件列出的供應商（docs.cline.bot 導覽列實錄）：Alibaba Qwen、Anthropic／Claude Code、AWS Bedrock、DeepSeek、Google Gemini、MiniMax、OpenAI（Codex）、OpenRouter、Poolside、Z AI（Zhipu AI），外加「Other 30+ Providers」。CLI 端另確認：`cline local`＋Local Models 分頁（Ollama／LM Studio）。
```

**結論**：支援多種模型供應商，包括 DeepSeek、NVIDIA 相容端點。

---

## 護欄核實

**來源**：`/home/hatch/workspace/collaboration/meetings/2026-12-17-it-cline/report.md` 行 52

```
| `--data-dir <路徑>` | 隔離本地狀態目錄，**自動啟用 sandbox 模式** | 獨立 HOME 的實作手段 |
```

**結論**：支援隔離模式，適合農場派工環境。

---

## 日期

2026-12-17