# IT Independent Review: Scrapling and last30days

## Verdict
Both are "installable with guardrails". Scrapling carries lower risk; adding version pinning and per-site terms checks is sufficient. last30days has stricter conditions: verification that the hook is disabled and an audit confirming no keys in the environment must be completed before first use is permitted; if verification does not pass, do not install.

## Evidence
- Review basis: two first-hand review summaries by Pudding; documentation review, no web access during the review
- Scrapling: BSD-3, 17MB, cookies are a normal scraping function, no signs of credential reading
- last30days: MIT, 76MB, SECURITY.md is complete with no telemetry, cookies are off by default; when the environment has a key, summaries are automatically sent out and reordered

## Guardrails
- Scrapling: separate venv, scrape only public content, reasonable request frequency, do not bypass login walls, never supply cookies, version pinning, check robots.txt site by site, dependency audit
- last30days: do not provide cookies, do not place keys, disable auto-install and the hook, send only public questions; after installation, verify that the hook is truly disabled, audit the environment for keys, manually review and lock versions for the external CLI

## Install
1. Install Scrapling with pip into a separate venv and lock the version in the index
2. Disable auto-install and the hook when installing last30days
3. Before the first run, perform an environment key audit and retain the results

## Scores
| Metric | Score |
|------|------|
| Installation difficulty | 2 |
| Licence risk | 2 |
| Feature completeness | 4 |
| Community activity | 4 |
| Maintenance frequency | 4 |

## By model
- Model: Qianwen qwen/qwen4-35b-a3b (IT review); Pudding compiled and added to the repository
- Date: 2026-12-17

## Date
2026-12-17

## Sources
- https://github.com/D4Vinci/Scrapling
- https://github.com/mvanhorn/last30days-skill
