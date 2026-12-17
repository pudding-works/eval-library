# YouTube Automated Scraping Evaluation

## Verdict
This risk assessment is not legal advice. New video detection uses only the official Data API; polling RSS is prohibited (robots.txt explicitly Disallow /feeds/videos.xml); scraping uses zero cookies, low frequency, and a circuit breaker. Guardrails reduce the risk of being banned but do not eliminate the ToS violation itself; public release and a paid proxy require a decision by the owner.

## Evidence
- yt-dlp GitHub issues #10128 (IP flagged for one week to several months), #10085 (cookies cause account bans), #13831 (captions 429; maintainer recommends --sleep-subtitles 60)
- youtube-transcript-api (jdepoix, 8723 stars) README: cloud IPs are blocked on a large scale; static proxies get banned
- Google official documentation: captions.list 50 units, download 200 units, default 10,000 units/day; download requires the video owner's OAuth; for third-party videos, only caption track metadata is obtainable
- YouTube robots.txt and ToS: automated access requires written permission
- Original source: local audit copy (not published), full text survey.md

## Guardrails
- Detect new videos with the official API (playlistItems.list, 1 unit each), daily usage ≤ 50% of the quota
- Zero cookies, do not use --cookies-from-browser, do not scrape with the primary account
- Request interval ≥10 seconds with jitter, captions ≥60 seconds, concurrency＝1
- Stop and alert after 3 consecutive 429/bot-check responses; do not retry by forcing through
- Retain request logs for ≥30 days

## Install
1. Route the official API key through Secure Vault; do not commit it to the repository
2. Hard-code the sleep and circuit breaker parameters in the scraping script
3. Use grep to verify that feeds/videos.xml is absent and that the string cookies does not appear

## Scores
| Metric | Score |
|------|------|
| Installation difficulty | 2 |
| Licensing risk | 4 |
| Feature completeness | 3 |
| Community activity | 5 |
| Maintenance frequency | 5 |

## By model
- Model: Qianwen qwen/qwen4-35b-a3b (legal survey); Pudding organized and added it to the repository
- Date: 2026-12-17

## Date
2026-12-17

## Sources
- https://github.com
