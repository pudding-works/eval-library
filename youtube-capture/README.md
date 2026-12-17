# YouTube Capture: Compliance and Fetching Risk Survey

## Verdict
This ToS / policy review is not legal advice. Verdict: use only the official YouTube Data API; do not perform unauthorised automated fetching. Polling RSS is not used (robots.txt explicitly Disallow /feeds/videos.xml). All use within platform terms and public-access boundaries.

## Evidence
- Google official documentation: captions.list 50 units, download 200 units, default 10,000 units/day; download requires the video owner's OAuth; for third-party videos, only caption track metadata is obtainable
- YouTube robots.txt and ToS: automated access requires written permission

## Guardrails
- Detect new videos only with the official YouTube Data API (playlistItems.list, 1 unit each), daily usage at or below 50% of the quota
- No unauthorised automated fetching, no cookies, no RSS polling
- Respect quota limits; stop on quota or rate-limit responses
- Retain request logs for at least 30 days

## Install
1. Keep API credentials out of the repository
2. Use only official Data API endpoints within published quota
3. Verify that feeds/videos.xml polling is absent from the code

## Scores
| Metric | Score |
|------|------|
| Installation difficulty | 2 |
| Licensing risk | 4 |
| Feature completeness | 3 |
| Community activity | 5 |
| Maintenance frequency | 5 |

## By model
- Model: Qianwen qwen/qwen4-35b-a3b (ToS / policy review); Pudding organised and added it to the repository
- Date: 2026-12-17

## Date
2026-12-17

## Sources
- https://developers.google.com/youtube/v3
- https://www.youtube.com/robots.txt
- https://www.youtube.com/t/terms
