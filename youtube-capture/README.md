# YouTube 自動抓取評估

## 結論
風險評估非法律意見。新片偵測只用官方 Data API，禁止輪詢 RSS（robots.txt 明確 Disallow /feeds/videos.xml）；抓取零 cookies、低頻、斷路器。護欄降被封風險，不消除 ToS 違約本身；公開發布與付費代理需老闆裁決。

## 證據
- yt-dlp GitHub issues #10128（IP 標記一週至數月）、#10085（cookies 致帳號封鎖）、#13831（字幕 429，維護者建議 --sleep-subtitles 60）
- youtube-transcript-api（jdepoix，8723 stars）README：雲端 IP 大面積被封，靜態代理會被 ban
- Google 官方文件：captions.list 50 units、download 200 units、預設 10,000 units/日；download 需影片擁有者 OAuth，第三方影片只拿得到字幕軌中繼資料
- YouTube robots.txt 與 ToS：自動化存取需書面許可
- 原始資料：~/workspace/collaboration/meetings/2026-12-17-legal-youtube/research/，全文 survey.md

## 護欄
- 官方 API 偵測新片（playlistItems.list 各 1 unit），日用量 ≤ 配額 50%
- 零 cookies、不用 --cookies-from-browser、主力帳號不碰抓取
- 請求間隔 ≥10 秒加抖動，字幕 ≥60 秒，並發＝1
- 連續 3 次 429/bot-check 即停並告警，不重試硬闖
- 請求日誌留存 ≥30 天

## 安裝步驟
1. 官方 API key 走 Secure Vault，不入庫
2. 抓取腳本寫死 sleep 與斷路器參數
3. grep 檢查無 feeds/videos.xml、無 cookies 字樣

## 評價欄
| 指標 | 評分 |
|------|------|
| 安裝難度 | 2 |
| 授權風險 | 4 |
| 功能完整性 | 3 |
| 社群活躍度 | 5 |
| 維護頻率 | 5 |

## 署名模型
- 模型：千問 qwen/qwen4-35b-a3b（法務 survey）；布丁整理入庫
- 日期：2026-12-17

## 日期
2026-12-17

## 來源
- https://github.com
