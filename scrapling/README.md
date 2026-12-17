# Scrapling 網頁爬蟲框架評估

## 結論

**建議採納。** Scrapling 是功能完整、授權清晰的網頁爬蟲框架，適合 AI Agent 作為外部資料來源。其 BSD-3-Clause 授權允許商業使用，且內建反爬機制支援，對接 CDN 與雲端服務。

---

## 證據

- **授權**：BSD 3-Clause License
- **最新版本**：0.5.4
- **下載量**：PyPI 顯示穩定下載量，GitHub 觀測至 2026-12 期間持續活躍
- **授權來源**：`/home/hatch/workspace/audits/Scrapling/LICENSE` 檔案核實

- **發行渠道**：
  - PyPI 包名：Scrapling
  - Docker 映像：`pyd4vinci/scrapling`、`ghcr.io/d4vinci/scrapling:latest`
  - 官方文件：https://scrapling.readthedocs.io

---

## 護欄

- **授權護欄**：BSD 3-Clause 允許商業使用、修改、分發；不允許未經授權商用著作權持有人姓名
- **安裝安全**：建議使用官方信任來源（PyPI 或官方 Docker 映像）安裝；支援 `pip install "scrapling[all]>=0.5.4"`
- **執行隱私**：不自動收集使用者資料；安裝瀏覽器時需手動執行 `scrapling install --force`
- **模型控制**：非 AI 模型框架，無模型授權風險

---

## 安裝步驟

1. 確保 Python 3.10+ 環境
2. 安裝框架：`pip install "scrapling[all]>=0.5.4"`
3. （可選）安裝瀏覽器支援：`scrapling install --force`
4. 設置資料目錄：`export SCRAPLING_DATA_DIR=/path/to/data`
5. 驗證安裝：`scrapling --version`

Docker 安裝選項：
```bash
docker pull ghcr.io/d4vinci/scrapling:latest
```

---

## 評價欄

| 指標 | 評分 |
|------|------|
| 安裝難度 | 2 |
| 授權風險 | 1 |
| 功能完整性 | 5 |
| 社群活躍度 | 4 |
| 維護頻率 | 5 |

---

## 署名模型

- **模型**：千問（qwen/qwen4-35b-a3b）
- **日期**：2026-12-17

---

## 日期

2026-12-17