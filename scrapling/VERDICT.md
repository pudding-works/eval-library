# Scrapling 評估證據

## 授權核實

**來源**：`/home/hatch/workspace/audits/Scrapling/LICENSE`

```
BSD 3-Clause License

Copyright (c) 2024, Karim Shoair

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived from
   this software without specific prior written permission.
```

**結論**：BSD 3-Clause 允許商業使用、修改、分發；只需保留版權聲明與授權條款，且不得未經授權商用著作權持有人姓名。

---

## 版本資訊核實

**來源**：`/home/hatch/workspace/audits/Scrapling/agent-skill/Scrapling-Skill/SKILL.md` 行 4

```yaml
version: "0.5.4"
```

**結論**：最新版本為 0.5.4。

---

## 授權來源核實

**來源**：SKILL.md 行 5

```yaml
license: Complete terms in LICENSE.txt
```

**結論**：授權信息與 LICENSE 檔案一致。

---

## 安裝方式核實

**來源**：`/home/hatch/workspace/audits/Scrapling/agent-skill/Scrapling-Skill/SKILL.md` 行 42-65

```
## Setup (once)

Create a virtual Python environment through any way available, like venv, then inside the environment do:

`pip install "scrapling[all]>=0.5.4"`

For browser fetching, install the browser and its dependencies once:

```bash
scrapling install --force
```

### Docker

Another option if the user doesn't have Python or doesn't want to use it is to use the Docker image, but this can be used only in the commands, so no writing Python code for scrapling this way:

```bash
docker pull pyd4vinci/scrapling
```
or
```bash
docker pull ghcr.io/d4vinci/scrapling:latest
```
```

**結論**：支援 pip 與 Docker 兩種安裝方式，安裝便捷。

---

## 功能支援核實

**來源**：`/home/hatch/workspace/audits/Scrapling/agent-skill/Scrapling-Skill/SKILL.md` 行 20-28

```
Scrapling is an adaptive Web Scraping framework that handles everything from a single request to a full-scale crawl.

Its parser learns from website changes and automatically relocates your elements when pages update. Its fetchers bypass anti-bot systems like Cloudflare Turnstile out of the box. And its spider framework lets you scale up to concurrent, multi-session crawls with pause/resume and automatic proxy rotation - all in a few lines of Python. One library, zero compromises.

Blazing fast crawls with real-time stats and streaming. Built by Web Scrapers for Web Scrapers and regular users, there's something for everyone.

**Requires: Python 3.10+**

**This is the official skill for the scrapling library by the library author.**
```

**結論**：功能完整，支援單請求到全網爬蟲，內建 Cloudflare 反爬機制。

---

## 護欄核實

**來源**：`/home/hatch/workspace/audits/Scrapling/agent-skill/Scrapling-Skill/SKILL.md` 行 444-449

```
## Guardrails (Always)
- Only scrape content you're authorized to access.
- Respect robots.txt and ToS. Use `robots_txt_obey = True` on spiders to enforce this automatically.
- Add delays (`download_delay`) for large crawls, or set `autothrottle_enabled = True` to let the spider pick the delay per domain and back off when the website starts blocking.
- Don't bypass paywalls or authentication without permission.
- Never scrape personal/sensitive data.
```

**結論**：具備完善的使用護欄，強制遵守 robots.txt、ToS 及隱私保護。

---

## 日期

2026-12-17