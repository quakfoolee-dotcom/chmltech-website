# Arena (arena.ai, formerly LMArena) leaderboard — notes (refresh 2026-12-07)

Retrieved 2026-12-07. Pages cited as source_url: https://arena.ai/leaderboard/{text,webdev,vision,search,document,agent}.
Data source: official Hugging Face dataset **lmarena-ai/leaderboard-dataset** (https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset, CC-BY-4.0).
HF API lastModified **2026-12-05T04:04:39Z, head commit 64c90b10** ("Keep agent_capability as the default subset"). All 19 `latest` parquets were downloaded pinned to that commit into /home/claude/llmrefresh5/dl/arena/ (plus api.json, README.md, commits_p0-3.json/commits.json = 200 most recent commits back to 2026-10-29, config_commits.json).
HF API rate-limited this IP twice (HTTP 429 "retryAfter" ~105 s); waited and retried, no workaround used.
Scripts: /home/claude/llmrefresh5/scripts/arena_build.py and arena_full.py (copies of the Dec 1 scripts; changes: retrieved_date 2026-12-07, output path, commit-fallback text, extra staleness note on Tool Hallucination rows). Run: `python3 -I arena_build.py <dl dir> <raw dir>`; `python3 -I arena_full.py <dl dir>`.
Rows: category `overall`, max leaderboard_publish_date per config. Benchmark names: same 17 as Dec 1 (checked programmatically).

## Board dates and latest dataset commit per config
| Board (config) | leaderboard_publish_date | Commit (date UTC) | Models | Rows kept |
|---|---|---|---|---|
| Text SC (text_style_control) | 2026-11-22 (unchanged) | d3e66065 (2026-11-23) | 427 | top 60 (all 427 in arena_full) |
| Text raw (text) | 2026-11-22 (unchanged) | 27ab0766 (2026-11-23) | 427 | top 60 |
| **WebDev / Code Arena (webdev)** | **2026-12-04** | 5a89dee6 (2026-12-05); also ab9dd05c "Update webdev for 2026-12-02" (2026-12-03) | 165 | top 60 (all 165 in arena_full) |
| Vision SC / raw | 2026-11-25 (unchanged) | 4e9c2f14 / 3ea79dac (2026-11-26) | 170 | top 60 each (all 170 SC in arena_full) |
| Search SC / raw | 2026-11-19 (unchanged) | cbb7cb2c / bd6992ac (2026-11-20) | 45 | all |
| Document SC / raw | 2026-11-30 (unchanged) | 877aaef6 / f49d2f9e (2026-12-01) | 48 | all |
| **Agent aggregate (agent)** | **2026-12-04** | 230c21ab (2026-12-05) | 78 | all |
| Agent signals: task_outcome_explicit, praise_complaint, steerability, bash_reliability | 2026-12-04 | 6b516659, 1ce79cd1, b96bbbcb, 92a0e4f6 (2026-12-05) | 78 | all |
| Agent tool_hallucination (retired signal) | **2026-11-22 (NOT updated)** | 5f12a4e9 (2026-11-23) | 69 | all |
| Agent bash_recovery_steps (retired) | 2026-10-08 | older than 200 most recent commits (before 2026-10-29) | 52 | all |
| Agent agent_capability | 2026-12-04 | 354a0935 (2026-12-05) | 78 | all (overall only) |
Agent configs were updated daily on Dec 2, 3 and 4 (publish dates 12-02/12-03/12-04); only the latest (12-04) is kept.
Unused but updated: agent_task_outcome 66a82886, agent_tool_efficiency 3a927732 (both 2026-12-04).

Totals: arena.scores.json 1075 rows (17 boards; Dec 1: 1021); arena_full.scores.json 762 rows (Dec 1: 759); arena.models.json 196 records (Dec 1: 190; developer + licence only).

## Changes since Dec 1
- WebDev (12-04) new: GLM-5.4 (Max) #16 1691.07; Ergo (amazon) #39 1617.10; Qwen4-35B-A3B #56 1563.21; Ernie 5.5 Flash Preview. Dropped: DeepSeek-V4.1-Flash-20260910 (Max). **MiniMax-M4 is NOT on WebDev** (no row in the full 165-model list).
- Agent (12-04, all 6 updated boards) new: MiniMax-M4 #17, GLM-5.4 (Max) #27, Ergo #39, Qwen4-35B-A3B #46, plus Gemini 4 Neon (xHigh), Gemini 4 Hydrogen (xHigh), GPT-5.6 Luna (xHigh), GPT-5.5, GPT-5.5 (xHigh), GPT-5.4 (High), DeepSeek-V4-Pro (High, 20260813), MiMo-V2.5-Pro. Dropped: Gemini 4 Neon (High), Gemini 4 Hydrogen (High), Hy4 preview (Neon/Hydrogen variant swapped High -> xHigh).
- Amazon's model is listed only as **"Ergo"** (not "Ergo 1.0"); licence column "Amazon Ergo Open-Weights License".
- Licence column: MiniMax-M4 "MiniMax Community License", Qwen4-35B-A3B "Apache 2.0", **GLM-5.4 (Max) "Proprietary"**, Ernie 5.5 Flash Preview "Apache 2.0" (as listed; not verified).
- Text, Vision, Search, Document: no new releases since Dec 1 (rows identical except retrieved_date/commit text).

## Top 3
- Text SC (11-22): Gemini 4 Carbon (High) 1526.54; Gemini 4 Argon (High) 1519.81; Gemini 4 Neon (High) 1512.23 (Argon is deprecated per the refresh leads; still listed by Arena).
- WebDev (12-04): Claude Opus 5.5 (Max) 1817.9403; Claude Fable 5.2 (xHigh) 1817.9390 (order swapped vs Dec 1; gap 0.0013); Claude Sonnet 5.5 (xHigh) 1772.23; GPT-6.2 Astra (Max) #4 1771.28.
- Vision SC (11-25): Claude Fable 5 (High) 1309.35; Claude Fable 5.2 (Max) 1302.13; Claude Opus 4.7 1298.86.
- Agent aggregate (12-04, fraction): Fable 5.2 (Max) 0.3341; Opus 5.5 (Max) 0.2471; Gemini 4 Neon (xHigh) 0.2131.
- Agent agent_capability (12-04, index points): Fable 5.2 (Max) 1434.83; Opus 5.5 (Max) 1347.76; Gemini 4 Neon (xHigh) 1313.82.

## Agent restructure (carried over from Dec 1, re-checked in dataset only)
agent_capability remains `default: true` (latest "Keep agent_capability as the default subset" commit 64c90b10, 2026-12-05). The old `agent` aggregate is still updated (12-04) and is written as "Arena Agent (aggregate)" (unit IPS fraction). agent_capability overall = "Agent Arena Index" is still my inference (see Dec 1 notes; Arena pages https://arena.ai/blog/introducing-the-agent-arena-index and https://arena.ai/resources/agent-arena-signals were not re-fetched this run). The Agent Arena Index rescaling (1000 x IPS + anchor) is described in that blog post.

## Method (unchanged)
Text/Vision/Search/Document/WebDev: crowdsourced anonymous pairwise votes, Bradley-Terry on an Elo-like scale with 95% CI; style control is default for Text and Vision (README). Agent: sessions in Arena's own Agent Mode harness, models as orchestrators, IPS net-improvement signals. Limitations stated: Agent Arena evaluates orchestrators in Arena's own harness; pairwise boards reflect Arena's voter population.

## Not extracted / not reached
Category sub-boards, agent_task_outcome, agent_tool_efficiency, factuality, image/video arenas. Live arena.ai leaderboard pages not fetched (403 Cloudflare challenge on Dec 1; not attempted or bypassed; WebFetch not used).

## Facts I am unsure about
- Whether arena.ai live pages show exactly these numbers and which Agent view is the site default.
- agent_capability = "Agent Arena Index" mapping (inferred).
- "Ergo" in Arena = Amazon Ergo 1.0 (amazon.ergo-1.0) — name match assumed, Arena gives no version.
- GLM-5.4 (Max) licence "Proprietary" in Arena vs any open-weights claims elsewhere; Ernie 5.5 Flash Preview "Apache 2.0".
- Tool Hallucination board is stale (11-22) relative to other Agent boards (12-04).
- Several older OpenAI models (GPT-5.4 (High), GPT-5.5) newly appear on Agent boards on 12-04 — reason not stated.
- cost_per_task_p50 unit in `agent` config still unstated; cost_per_task_usd left null.
