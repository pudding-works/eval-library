# Skill Review: muse-skills and Concat

## Verdict
muse-skills (jasonbitsmith) is a zero-code idea list; with no licence file, not adopted due to missing licence; only general workflow concepts were considered. The Taipei version is highly feasible and is a marketing content product. Concat (jub0t) is AGPL fully automatic video editing; self-compiling on Linux is costly, so it is put on hold for now and will be re-evaluated when the video pipeline requires programmatic editing.

## Evidence
- muse-skills: only a README of 4,402 lines plus images, a list of 300 pain points, no licence file
- Concat: AGPL-3.0, 137MB, a Rust desktop application with 2,227 files, built-in MCP, claims to be fully local; the official build mainly targets Windows/macOS and is unsigned, while on Linux self-compilation requires Rust 1.93+
- Full text: local audit copy (not published) (Pudding personally reviewed the cloned source code; not installed)

## Guardrails
- Do not copy and adapt unlicensed content in its entirety; only general workflow concepts were considered
- Do not compile or install Concat before its dependencies are audited; have legal review before any external AGPL release

## Install
1. Do not install muse-skills; the marketing team writes its own Taipei-version list
2. Put Concat on hold; when the requirement arises, first ask legal's three questions and use a sandbox

## Scores
| Metric | Score |
|------|------|
| Installation difficulty | 4 |
| Licence risk | 3 |
| Feature completeness | 3 |
| Community activity | 3 |
| Maintenance frequency | 3 |

## By model
- Model: Pudding Muse Spark 1.3, personally reviewed and compiled
- Date: 2026-12-17

## Date
2026-12-17

## Sources
- https://github.com
