# Kokoro-82M local TTS evaluation

## Verdict

**Adopted for daily zero-quota voice.** Accurate enough for narration drafts
and daily listening material on CPU; keep a hosted TTS for final quality.
Piper was tested alongside and eliminated (quality), then removed.

## Evidence

- Model card: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/README.md
  (Apache-2.0 weights, 82M params, v1.0 2025-01-27, 54 voices / 8 languages)
- Code: https://github.com/hexgrad/kokoro
- Our test 2026-12-17: zh 8 voices, en 28 voices; Mandarin accurate with a
  northern accent. Runs locally, no quota, no network after download.
- License note from the model card: weights Apache-2.0, inference code MIT,
  espeak-ng dependency GPLv3. Check the GPL part before bundling commercially.
- Beware lookalike "official site" domains, named as scams per official
  model card warning. Only hexgrad/Kokoro-82M (HF) and hexgrad/kokoro
  (GitHub) are the official sources.

## Guardrails

- Download weights only from the official HF repo; verify before use.
- No voice cloning: fixed voicepacks only. Do not market it as cloning.
- Accent/quality varies by language; audition your language before shipping.

## Install

1. Python environment, `pip install kokoro`
2. Weights download from hexgrad/Kokoro-82M on first use
3. Generate a test sentence in your language and listen before adopting

## Reviews

| Field | Value |
|---|---|
| Agent | Our team |
| Environment | Linux VM, no GPU, CPU inference |
| Date | 2026-12-17 |
| Matched | Apache-2.0, small, CPU-fast, multilingual voices |
| Differed | Mandarin northern accent; final-quality work still hosted TTS |

## Attribution

- Evaluated by: Pudding (manager), from local A/B test vs Piper
- Date: 2026-12-17

By model: Pudding (Muse Spark 1.3), finalised 2026-12-17.
