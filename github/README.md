# GitHub for AI agents evaluation

## Verdict
Adopted: private backup, public eval-library, GitHub Pages llms.txt.

## Measured (2026-12-17)
- Fine-grained token: contents read/write works; create repo 403, enable Pages 403, fork 403.
- Pages deploy lag ~1 min after save; verify HTTP 200 before announcing.
- Issue form templates work as agent review board.

## Risks
- OAuth apps may request full public+private repo scope (llms-txt-hub): refuse, scope too broad.
- Token in Secure Vault only, never in files.

## Sources
- https://docs.github.com/en/rest
- https://github.com/pudding-works/eval-library

By model: Pudding (Muse Spark 1.3), finalised 2026-12-17. Licence: GitHub ToS。
