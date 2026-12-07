# Agentic benchmarks: source notes (prefix `agentic`), refresh 2026-12-07

All sources were retrieved on 2026-12-07 with `curl` (HTTPS proxy, TLS verified) into /home/claude/llmrefresh5/dl/agentic/ (fetch list: scripts/agentic_fetch.sh). Parsers are /home/claude/llmrefresh5/scripts/agentic_*.py (copied from the Dec 1 scripts; run with `python3 -I`). Changes to scripts: paths/date; Terminal-Bench leaderboard updated_at in notes; Vending-Bench 2 cost chunk now found by content (hash changed to 27.BDyqRDh0.js) and the "New" list regex no longer depends on the variable name; ARC rows now copy the board's per-entry tooltip note and flag entries with rankingEligible=false. Same 26 benchmark names as Dec 1 (checked by script). `agentic.models.json` is empty (these boards publish no model specs). **1,515 score rows** (Dec 1: 1,510). Full diff against content/llm/raw/agentic.scores.json: work_agentic/assemble.log; summary script agentic_diffsum.py.

## Ranked boards
### Terminal-Bench 4.1: https://www.tbench.ai/
- Measures: agent + model completing hard terminal tasks in containers; accuracy = resolution rate over n_trials (330), with 95% CI half-width; COST = total spend for all trials.
- Source: RSC flight rows of leaderboard 947c0b13. Leaderboard record **updated_at 2026-12-05T00:15:14Z** (Dec 1: 2026-11-26). **70 rows** (was 67), all n_trials 330. No rows removed; no existing score/CI/cost changed; 39 rows changed rank only.
- New rows:
  - **Qwen4 Max** (Alibaba; mini-swe-agent; xhigh): 45.15 +/- 3.54, $1,286.52, rank 28 (tied with Opus 5 medium). Row metadata date 2026-11-16 but created 2026-12-01.
  - **GLM 5.4** (Z.ai; Claude Code; max): 44.24 +/- 3.36, $1,517.82, rank 31. Dated 2026-12-02, created 2026-12-03. Board writes "GLM 5.4" (space), unlike "GLM-5.3".
  - **Amazon Ergo 1.0** (Amazon; mini-swe-agent; max): 33.94 +/- 3.8, $1,708.88, rank 42. Dated 2026-12-01, created 2026-12-05.
- No MiniMax M4 or Qwen4-35B-A3B rows. Copilot Fusion still rank 1 (71.21 +/- 2.88, $1,987.33); docs.github.com Copilot Fusion page re-fetched today and still says "intelligent runtime model router and orchestrator" - router, not a single model (flag kept in notes). Muse Spark 1.3 still shows $0 (cost null).
- Limitations: board does not mark verified vs submitted; scaffold differs between rows (Claude Code, Codex, mini-swe-agent, etc.), so rows compare systems, not bare models.

### ARC-AGI (1, 2, 3): https://arcprize.org/leaderboard
- Measures: abstract reasoning puzzles (ARC-AGI-1/2, Semi-Private sets; score fraction 0-1, cost per task) and ARC-AGI-3 interactive games (Standard and Provider Adapter harnesses).
- Source: RSC `groups` with `$` references resolved; display=false skipped; release date >= 2025-06. **129 groups** (was 127). Flight text changed since Dec 1.
- **New entries (2 rows), both ARC Prize 2026 Kaggle winners, dated 2026-12-04, rankingEligible=false:**
  - "Yi-Chia Chen @ Fields Model" on ARC-AGI-2: 0.9125, ~$0.27/task (estimated from GPU time).
  - "Tufa Labs" on the ARC-AGI-3 Standard-harness board: 0.7256, ~$0.22/game, $12.105 total.
  - Tooltips say both are **Kaggle Private-dataset scores, not Semi-Private**, and Tufa Labs used its own harness, not the Standard harness. Kept (they are on the board) but notes say NOT COMPARABLE; exclude them from model rankings.
- **Score changes (5, older models):** ARC-AGI-1 Magistral Medium 0.0591 -> 0.055; Magistral Medium (Thinking) 0.0612 -> 0.06; o3-Pro (Low) 0.4433 -> 0.41667. ARC-AGI-2 GPT-5 Nano (Medium) 0.0088 -> 0.00833; GPT-5.6 Luna (Max) 0.5954 -> 0.58056. No explanation on the board.
- **Cost changes:** 39 rows changed cost by more than 1%, plus 53 more by float noise or rounding. Most are earlier rounded values now shown at full precision.
  - **The big ones are GPT-6.2 Astra/Sol on ARC-AGI-3.** On Provider Adapter, total cost rose about 3x (e.g. Astra Max $4,106.96 -> $12,978.13; Sol Max $1,494.19 -> $4,565.14). On Standard it rose about 20-30% (Astra Max $24,168.91 -> $29,505.92). Scores are unchanged. The board gives no explanation. The Sol rows carry the "Partial dataset coverage ... costs include recorded usage only" note; the Astra Max rows do not.
- **Tooltip notes are now copied** into the notes field (6 rows). They cover GPT-5.6 Terra (Max), GPT-5.2 (XHigh) and GPT-5.2 Pro (High), each with an incomplete task count on ARC-AGI-2, and Claude Fable 5.2 (Max) on ARC-AGI-3, where 28 of 55 games hit the 12-hour limit.
- No rows for GLM-5.4, Ergo, MiniMax M4 or Qwen4.
- Limitation: ARC-AGI-3 "cost" is not defined on the page, so it is recorded as cost_total_usd.

### Vending-Bench 2: https://andonlabs.com/evals/vending-bench-2
- Measures: long-horizon agent running a simulated vending business for a year; score = mean final money balance (USD) +/- SEM; cost = mean API cost per run.
- Source: runs from JS chunk DS5FqaOZ.js, which is **byte-identical to Dec 1**. The cost table and "New" list moved to chunk 27.BDyqRDh0.js (was 26.CsMLAciW.js); 73 cost entries; "New" list unchanged. **77 rows, identical to Dec 1** (Gemini 4 Neon still rank 1, $16,843.41 +/- 972.12).
- **No GLM-5.4 or GPT-6.2 runs.** The names appear only in other chunks: GLM-5.4 in a date map (2026-11-23), colour maps and an open-model name set; GPT-6.2 Astra in a per-provider "latest model" map. These suggest runs may be coming, but there are no results.
- No update date is shown.

## Context boards (not ranked); rows rebuilt from today's downloads
- **Byte-identical to Dec 1, so rows are carried forward** (rebuilt and verified equal except retrieved_date):
  - SWE-bench index.html (Verified/Multilingual). Stale: newest entries 2026-02-26 and 2026-02-20.
  - OSWorld 2.0 official-results.json (updatedAt 2026-12-01; 57 results) and home page.
  - OSWorld-Verified: verified and self-reported xlsx files, and home page.
  - BFCL V4: data_overall.csv and page (Last Updated 2026-04-12).
  - Aider Polyglot: YAML and page (last updated November 20, 2025).
  - METR Time Horizon 1.1: YAML. The page HTML differs only in a CSS version string and the order of a localisation map; it still says "no longer actively updated".
  - All 46 tau submission.json files.
- **Changed bytes, same rows:**
  - SWE-Bench Pro (Scale): only chunk hashes in the page changed. The parsed rows are identical (25 Public + 14 Private; newest 2026-07-09).
  - tau manifest: one new voice submission (fullplex-1_resia_2026-11-18). Voice boards are not extracted.
  - taubench.com homepage: only the obfuscated footer e-mail changed. The text boards and top 3 are unchanged.

## What I could not read
Everything was reachable. I did not open the Kaggle write-ups or the GitHub repos linked from the new ARC Prize 2026 entries; the tooltip text is copied from the board data.

## Facts I'm unsure about
- **Copilot Fusion (TB 4.1 rank 1):** a router. Its score is not attributable to one model.
- **Qwen4 Max (TB 4.1):** dated 2026-11-16, but added on 2026-12-01. It was not on the board when we downloaded it on Dec 1, because the board's last update then was Nov 26.
- **GPT-6.2 ARC-AGI-3 costs:** total costs rose about 3x on Provider Adapter, with scores unchanged and no explanation. Treat these costs as unstable.
- **ARC Prize 2026 Kaggle rows:** these are Private-dataset results listed beside Semi-Private ones. They are not comparable and should not enter model rankings or the Pareto chart.
- **Five old-model ARC score revisions:** the board gives no explanation.
- **Unchanged caveats:** the tau "Avg Cost" unit is undefined; the SWE-Bench Pro scaffold for unstarred rows is inferred; SWE-bench, BFCL, Aider and METR are stale.
