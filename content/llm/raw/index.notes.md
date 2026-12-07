# index: composite / independent evaluation sources (retrieved 2026-12-07)

Downloads: /home/claude/llmrefresh5/dl/index/ (aa, aa/m = 88 per-model pages, epoch, vals, vectara, lb). Scripts: /home/claude/llmrefresh5/scripts/index_*.py
(copied from llmrefresh4; build: index_build.py with paths/dates/notes updated; parsers unchanged). All fetched with curl (HTTP 200); WebFetch not used.
Benchmark names identical to Dec 1. 1711 score rows, 153 model records.
- 153 rows: Artificial Analysis Intelligence Index v5.0.2
- 134 rows: Artificial Analysis Intelligence Index v5.0.2 - Time per Task
- 136 rows: Artificial Analysis Output Speed
- 151 rows: Artificial Analysis output tokens per Index task
- 69 rows: Artificial Analysis Coding Agent Index
- 135 rows: Epoch Capabilities Index (ECI)
- 116 rows: FrontierMath Tiers 1-3 v2 (Epoch AI)
- 88 rows: FrontierMath Tier 4 v2 (Epoch AI)
- 218 rows: GPQA Diamond (Epoch AI run)
- 31 rows: SWE-bench Verified (Epoch AI run)
- 45 rows: Vals Index v2.2
- 120 rows: Vectara Hallucination Leaderboard (HHEM)
- 45 rows: LiveBench 2.0 - long_agentic
- 45 rows: LiveBench 2.0 - reasoning
- 45 rows: LiveBench 2.0 - coding
- 45 rows: LiveBench 2.0 - browser
- 45 rows: LiveBench 2.0 - data_analysis
- 45 rows: LiveBench 2.0 - research
- 45 rows: LiveBench 2.0 - design

## VERSION / UPDATE STATUS (read first)
- AA Intelligence Index: still **v5.0.2** (methodology Version History unchanged, "Version 5.0.2, November 2026 to current"). Leaderboard fetched with header `RSC: 1`: 294 entries, 128 with an Index value, all effort settings full precision; all 128 match the per-model page payloads (0 mismatches). No Index score of any model present on Dec 1 changed. Many Time per Task values moved (AA re-measures speed); two cost changes: Step 5 $2.533 -> $1.478 per task, Nemotron 3.5 Super VL $0.545 -> $0.509.
- AA Coding Agent Index: v2.1, 69 pairs (was 68). No score changed.
- Epoch: /eci and hub "Updated Dec. 7, 2026"; benchmark_data.zip files dated 2026-12-07 (no Last-Modified header). Live ECI CSV and zip agree (264 models, 0 differences).
- Vals Index: still v2.2, page "Updated 12/3/2026" (was 11/25), 45 models (was 43). No existing value changed.
- Vectara: unchanged, "Last updated on November 30, 2026", 120 rows, byte-identical table rows.
- LiveBench 2.0: release folder still 20261106 (20261107-20261207 tested, all 404; JS bundle main.c4466d1c.js release list ends at 20261106; the "Last updated" text is now a variable, not a constant). Files re-uploaded Last-Modified Fri, 04 Dec 2026 23:56:20 GMT. 45 models (was 41).

## Artificial Analysis Intelligence Index v5.0.2 (https://artificialanalysis.ai/leaderboards/models ; method https://artificialanalysis.ai/methodology/intelligence-benchmarking)
- 9 evals in 4 categories at 25% each (unchanged). Cost per Task = weighted average USD per Index task, contestant calls only, measured cache-hit rates, at AA's current prices. Time per Task in seconds (UI minutes). Output Speed tokens/s.
- 153 Index rows = 128 current leaderboard settings + 25 deprecated settings from per-model pages.
- NEW on the leaderboard (each has ONE setting only on AA): MiniMax-M4 46.70 ($1.737/task, 1064 s, 148.7k tokens; AA $0.80/$3.10, released 2026-12-03, AA says NOT open weights); GLM-5.4 (Max) 41.68 ($5.082, 815 s, 79.4k tokens; $1.40/$4.40, 2026-12-02, AA: proprietary); Amazon Ergo 38.02 ($1.675, 419 s, 141.1k tokens; $1/$3, 2026-12-01, open weights, "Amazon Ergo Open Weight License") - AA's name is "Amazon Ergo" with no "1.0"; Qwen4 35B A3B (Xhigh) 24.71 ($0.552, 933 s, 205.1k tokens; $0.06/$0.36, 2026-12-04, Apache 2.0). Also new: Ling 3.2 Flash 32.66, Tencent Hy4 Flash 24.30, MiniCPM5-15B-A2.5B 10.85 (MiniCPM5-2B/1B listed without Index).
- Dropped from the leaderboard and now deprecated: MiniMax-M3, GLM-5.3 (Low/Max), Qwen3.8 27B (Non-reasoning/Low/Medium/Xhigh).

## DEPRECATED ON AA (rows kept from per-model pages; notes say "DEPRECATED ON AA", source_url = the page; values identical to Dec 1)
- NEW since Dec 1: GLM-5.3 (Max) 31.55 / (Low) 23.11 https://artificialanalysis.ai/models/glm-5-3 ; MiniMax-M3 19.05 https://artificialanalysis.ai/models/minimax-m3 ; Qwen3.8 27B Xhigh 20.11 / Medium 17.50 / Low 15.69 / Non-reasoning 10.03 https://artificialanalysis.ai/models/qwen3-8-27b
- As on Dec 1: GPT-6 Astra (Low..Max), GPT-6.1 Sol (Low..Max), Gemini 3.8 Flash (Low/Medium/High; Low has no cost/time/tokens), Inkling Small (+High), Muse Spark 1.3 (Max), Qwen3.8 Max (0902), Step 5 Preview.
- index.models.json: 153 AA records (secondary): 128 leaderboard + 25 deprecated; release date, licence, parameters, modalities, cutoff from per-model pages.
- Granite 4.2 8B / 3B: still listed without an Index value (as Dec 1).

## Artificial Analysis Coding Agent Index (https://artificialanalysis.ai/agents/coding-agents, RSC payload)
- 69 agent+model pairs, score 0-1, cost_per_task_usd = mean.costUsd. NEW leader: GitHub Copilot - Copilot Fusion (max) 0.6014, $4.13/task, isRouter: true (model creators Anthropic + OpenAI; AA article "GitHub Copilot Fusion orchestrates Anthropic and OpenAI models"; no underlying model named in the data). Then Antigravity CLI - Gemini 4 Neon (Xhigh) 0.5864.
- No score changed; four costs differ only in the 15th digit. No pairs yet for MiniMax-M4, GLM-5.4, Ergo or Qwen4 35B.

## Epoch AI (https://epoch.ai/benchmarks; https://epoch.ai/data/eci_scores.csv; https://epoch.ai/data/benchmark_data.zip)
- ECI (Bayesian), models released on/after 2025-05-01 (135 rows). New: Doubao Seed 1.8 145.54 (released 2025-12-18). 252 models re-estimated; big move: GPT-6.2 Sol 162.63 -> 168.08; Inkling 2 Mini 153.0 -> 151.67; others < 0.6. Leader Claude Fable 5.2 172.87 (hub card "173 top ECI"), Gemini 4 Neon 171.58, GPT-6.2 Astra 171.38. NO ECI yet for GLM-5.4, Ergo, MiniMax-M4, Qwen4-35B-A3B.
- New Epoch runs: glm-5.4_max (FM T1-3 0.674, T4 0.415, GPQA 0.905; started 2026-12-03; Epoch release date 2026-11-23), Ergo (0.698, 0.512, 0.915; started 2026-12-02; release 2026-12-01), inkling-2-mini_xhigh FrontierMath (0.411 / 0.098; started 2026-12-01), GPQA qwen3.8-27b_xhigh 0.892 and seed-1.8_high 0.811. No existing value changed; SWE-bench Verified unchanged. None of the new runs started before release. Pre-release runs flagged as on Dec 1 (gpt-6.2-astra_max, claude-fable-5-2, gemini-4-carbon_high, gpt-6-astra): 19 rows.
- No MiniMax-M4 or Qwen4-35B-A3B runs.

## Vals AI (https://www.vals.ai/benchmarks/vals_index)
- Vals Index v2.2 ("Updated 12/3/2026"). New: minimax/MiniMax-M4 61.651% ($2.351/test, compute_effort max) and amazon/ergo-1.0 56.239% ($2.177/test, reasoning_effort max, provider Bedrock); both have their own display slugs (no id mapping needed). Gemini 4 Neon and Inkling 2 Mini still mapped from internal ids google/cobalt-c-high-1p00 and thinkingmachines/inkling-mini-1117 by identical accuracy and cost (as Dec 1). alibaba/qwen3.8-max-internal kept under its id as on Dec 1 (page displays it as "Qwen 3.8 Max 0902", same numbers). No GLM-5.4 or Qwen4-35B.

## Vectara Hallucination Leaderboard (raw README, "Last updated on November 30, 2026")
- 120 rows, unchanged since Dec 1. None of the 4 new models.

## LiveBench 2.0 (https://livebench.ai/data/20261106/)
- 7 suites x 45 models. New: ergo-1.0 ("Ergo 1.0", Amazon, openweight), glm-5.4 (Z.AI, openweight false), minimax-m4 ("MiniMax M4", openweight TRUE in LiveBench map), qwen4-35b-a3b; all effort "max". No existing score changed. Ergo 1.0 browser = 0.0 with 0 of 25 tasks timed and $0 cost (looks like a non-run; unexplained). Gemini 4 Carbon/Argon costs doubled (prices 2/10 -> 4/20).

## Not reached / not used
- Nothing unreachable. AA Cyber/Decision indexes skipped as before.

## Facts I am unsure about
- MiniMax-M4 open weights: AA isOpenWeights false vs LiveBench openweight true.
- GLM-5.4 release date: AA 2026-12-02 vs Epoch 2026-11-23; AA marks it proprietary.
- Ergo naming: AA "Amazon Ergo", Vals "amazon/ergo-1.0", LiveBench "Ergo 1.0", Epoch "Ergo".
- LiveBench Ergo browser 0.0 likely a failed run, not a real score.
- Epoch GPT-6.2 Sol ECI +5.45 with no new run in the zip: reason not stated.
- Vals display-name mapping for internal ids is by identical numbers only.
- AA, Vals and LiveBench costs use different task sets and harnesses; not comparable.
