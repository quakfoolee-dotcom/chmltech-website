# Open-Source LLM Leaderboard — page changelog

## Site V5.188 — 2026-12-24
- Page layout pass: .os-jump, subgrid cards, .os-acc fold-outs, #fbox filter fold on phones, grouped benchmark table.

## Site V5.187 — 2026-12-24
- Explorer controls rebuilt as one panel (.os-panel in os-llm.css); mobile rows labelled with data-l.

## Site V5.186 — 2026-12-24
- Second pass over older boards and third red team: section 10 of refresh_2026_12_24.py; findings in redteam3_*.json.

## Site V5.184 — 2026-12-24
- Second red team (translation, image to SVG): corrections in section 9 of refresh_2026_12_24.py, findings in redteam_types_*.json. Translate Bench added (translate_bench.json). 470 models.

## Site V5.180 — 2026-12-24
- Two types without a benchmark added: translation and image to SVG (460 models). Settings: `NO_BENCH` in config.py. "Good to know" notes shown.

## Site V5.179 — 2026-12-24
- Chat tab opens on the AA Intelligence Index; red-team corrections applied; five more models (426). Details in the site CHANGELOG.

## Site V5.177 — 2026-12-24
- 48 models added (421), boards, downloads and prices refreshed. Details in the site CHANGELOG; every change in `refresh_2026-12-24/changes.json`.

## Site V5.87 — 2026-11-29
- Table header row aligned with its columns (class clash with the site's `.stack` layout class); card layout with labels and a "Sort by" select at 1000px and below.
- Counts made consistent: panel total says "across all eight types", per-type fit counts, panel picks ranked on the explorer's benchmark and clickable, filter-aware tab badges and "Rank by" counts, a "Show them too" link for models without a result, memory rounded the same for display and fit, cards follow the chosen precision.
- Hardware presets show usable memory; shorter labels.

## Site V5.86 (page draft V2) — 2026-11-28, published
- Real data replaces the V1 placeholders: 373 open-weight models from Hugging Face, 964 benchmark results on 48 maintainer-run boards, snapshot of Nov 28, 2026.
- Eight model types: chat and reasoning, coding, embeddings, rerankers, vision, document OCR, speech to text, text to speech.
- Research: five agents (one per type) using the Hugging Face API, the Ollama library, OpenRouter and each benchmark maintainer's board or data file.
- Red team: three independent agents (facts and licences, scores, coverage) — 105 findings, all applied:
  - 11 scores removed (attached to the wrong checkpoint or to a hosted API build), 27 corrected (e.g. Mistral Large 4 LiveBench), 10 Elo values rounded as the board shows them.
  - Licence classes corrected: Nemotron 3 (to free for commercial use), Orpheus TTS and dots.ocr (to with conditions).
  - Release dates, context length, active parameters and Q4 sizes corrected for 20+ models; dates that come from the Hugging Face repository are shown as a month.
  - 49 models added (e.g. DeepSeek R1 and V4 originals, MiMo-V2.5-Pro, Qwen3-Omni, Youtu-Parsing Omni, OXR 1.0, TeleOCR); 1 fine-tune removed; Omnilingual ASR moved to Meta's official repository.
  - Benchmarks that Artificial Analysis now labels Legacy, and boards run by a model's own developer, are flagged on the page.
- Primary ranking per type follows the scores red team: Arena Text, Arena WebDev, MTEB Multilingual v2, ViDoRe v3.1 reranking, AA MMMU-Pro, OmniDocBench v1.6, Open ASR English WER, AA Speech Arena.
- "Can I run it?" panel with 29 hardware presets (laptop GPUs to 8-GPU servers, Macs, AMD Strix Halo, DGX Spark, CPU-only), 4/8/16-bit.
- Twelve best-by-use-case cards, each with the best model on one 24 GB GPU and the best free for commercial use.
- Explorer with filters (licence, size, developer, region, fits hardware, Ollama, hide older), row details with every score and source.
- Charts: score vs memory (with best-for-size line), score vs downloads, licences by developer.
- AI dropdown gains "Open-Source Models" (between AI Models and AI Tools Landscape).

## V1 — 2026-11-28
- Layout sample with placeholder data.
