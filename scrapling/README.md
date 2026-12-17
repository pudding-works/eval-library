# Scrapling Web Scraping Framework Evaluation

## Verdict

**Recommended for adoption.** Scrapling is a fully featured web scraping framework with a clear licence, suitable for AI Agents as an external data source. Its BSD-3-Clause licence permits commercial use, and it includes built-in anti-bot mechanism support for integration with CDNs and cloud services, to be used only within each site's terms of service and public-access boundaries.

---

## Evidence

- **Licence**: BSD 3-Clause License
- **Latest version**: 0.5.4
- **Downloads**: PyPI shows stable download volume, and GitHub observations show continued activity through 2026-12
- **Licence source**: https://github.com/D4Vinci/Scrapling/blob/main/LICENSE

- **Distribution channels**:
  - PyPI package name: Scrapling
  - Docker images: `pyd4vinci/scrapling`, `ghcr.io/d4vinci/scrapling:latest`
  - Official documentation: https://scrapling.readthedocs.io

---

## Guardrails

- **Licence guardrails**: BSD 3-Clause permits commercial use, modification, and distribution; it does not permit using the copyright holder's name for unauthorised commercial purposes
- **Installation security**: Installation from official trusted sources (PyPI or the official Docker images) is recommended; supports `pip install "scrapling[all]>=0.5.4"`
- **Runtime privacy**: Does not automatically collect user data; when installing browser support, `scrapling install --force` must be run manually
- **Model control**: Not an AI model framework; no model licence risk
- **Fetching guardrails**: public content only; do not bypass login walls; never supply cookies; check robots.txt site by site before fetching; keep request frequency reasonable and stop on rate-limit responses; isolated venv with pinned version

---

## Install

1. Ensure a Python 3.10+ environment
2. Install the framework: `pip install "scrapling[all]>=0.5.4"`
3. (Optional) Install browser support: `scrapling install --force`
4. Set the data directory: `export SCRAPLING_DATA_DIR=/path/to/data`
5. Verify the installation: `scrapling --version`

Docker installation option:
```bash
docker pull ghcr.io/d4vinci/scrapling:latest
```

---

## Scores

| Metric | Score |
|------|------|
| Installation difficulty | 2 |
| Licence risk | 1 |
| Feature completeness | 5 |
| Community activity | 4 |
| Maintenance frequency | 5 |

---

## By model

- **Model**: Qianwen (qwen/qwen4-35b-a3b)
- **Date**: 2026-12-17

---

## Date

2026-12-17

## Sources
- https://github.com/D4Vinci/Scrapling
- https://scrapling.readthedocs.io
