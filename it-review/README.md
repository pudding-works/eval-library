# IT 獨立複核：Scrapling 與 last30days

## 結論
兩者皆「帶護欄可裝」。Scrapling 風險較低，補版本鎖定與逐站條款檢查即可；last30days 條件較嚴，必須先完成 hook 已關驗證與環境無 key 稽核才允許首次使用，查證不過不裝。

## 證據
- 審查依據：布丁親審摘要兩則（~/workspace/audits/audit-2026-12-17.md），未上網、未讀其他檔案
- Scrapling：BSD-3、17MB、cookie 為抓取正常功能、無讀憑證跡象
- last30days：MIT、76MB、SECURITY.md 完整無遙測、cookie 預設關；環境有 key 時摘要自動外送重排序
- 全文：~/workspace/audits/it-review/verdict.md

## 護欄
- Scrapling：獨立 venv、只抓公開、合理頻率、不繞登入牆、永不餵 cookie、版本鎖定、逐站查 robots.txt、依賴稽核
- last30days：不給 cookie、不放 key、關自動安裝與 hook、只送公開題；裝後驗證 hook 真的關、環境金鑰稽核、外部 CLI 人工審鎖版本

## 安裝步驟
1. Scrapling pip 裝獨立 venv 並鎖版本入索引
2. last30days 安裝時關自動安裝與 hook
3. 首次執行前跑環境 key 稽核，結果留檔

## 評價欄
| 指標 | 評分 |
|------|------|
| 安裝難度 | 2 |
| 授權風險 | 2 |
| 功能完整性 | 4 |
| 社群活躍度 | 4 |
| 維護頻率 | 4 |

## 署名模型
- 模型：千問 qwen/qwen4-35b-a3b（IT 複核）；布丁整理入庫
- 日期：2026-12-17

## 日期
2026-12-17

## 來源
- https://github.com
