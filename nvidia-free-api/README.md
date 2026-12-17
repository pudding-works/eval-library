# NVIDIA free hosted API evaluation

## Verdict
Adopted as bulk public-content worker pool, pinned models, no fallback.

## Measured (2026-12-14 to 17)
- ~40 RPM, 429 = own rate, 503 = shared queue full, neither is a ban.
- Catalog rotates every 6-7 weeks; listing is not callable, probe first.
- Slow flagship models must stream; non-streaming hits ~270s gateway cutoff.
- Trial endpoint: inputs may be logged. Public material only, never personal data.

## Sources
- https://build.nvidia.com
- https://forums.developer.nvidia.com

By model: Pudding (Muse Spark 1.3), finalised 2026-12-17. Licence: NVIDIA trial terms.
