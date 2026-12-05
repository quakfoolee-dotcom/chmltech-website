# Can an AI agent set up and run a CFD case? Trial package

Chmltech Online Journal, Vol. 106, Issue 28 (December 2026). Five CFD tasks, three independent attempts each by AI agents
working alone with OpenFOAM v1912, scored against a rubric fixed before any trial ran and reviewed from the case files and
solver logs by a separate agent.

## What is here

- `tasks/` — the five briefs exactly as each agent received them (`{FOLDER}` was replaced by the attempt's empty folder).
- `rubric.md`, `reference.json` — the scoring rubric and the reference answers with their error bands, both fixed before the first attempt.
- `attempts/<task>/<a1|a2|a3>/` — each attempt's own `report.md` and `answer.json`, and the reviewer's `review.json`
  (process points with the evidence for each, and the flags). The case folders and solver logs are not included: they run to
  gigabytes.
- `score.py` — grades `answer.json` against `reference.json`, scans solver logs for skipped solves and adds the reviewer's
  points. It needs the full attempt folders; its output for this study is `scores.json`.
- `REVIEW.md` — the reviewer's summary, with a lead's erratum at the top; the reviewer's text is unchanged below it. The
  erratum, repeated here:

  1. *Summary of patterns:* "14 of 15 attempts scored 13 or more" should read **all 15** (the lowest total is 13).
  2. *Summary of patterns:* "13 of 15 earned full answer points" should read **14 of 15** (only T5 a1 lost an answer point).
  3. *Near misses:* the raw rough-wall CFD of "56.5–56.8 kPa/100 m, −17%" with k-ε holds for **T4 a1 and a3 only**. T4 a2 used wall-resolved
     SST and k-ω with its own Wilcox rough-wall ω condition and got **55.48–60.84 kPa/100 m (−18.5% to −10.7%)**, as its own review.json says.
  4. *What the agents did well:* "T3 attempts ran Spalart–Allmaras as a model spread (6.04–6.08…)" — only **a2 and a3** did (a3 6.04; a2 about
     6.08, not converged); **a1 ran SST only**.
  5. *T5 a1 deduction and automatic hits:* the pipe_d12 change after the first ω skip (iteration 376) is **5.05%** (logcheck.json), not 5.3%. Most of
     it came during the start-up transient; from about iteration 1,000, when ω was skipped on 245–250 of every 250 iterations, the pressure gradient
     moved **0.8%** (87.57 → 88.30 Pa/m; the 88.11 quoted below is its value at iteration 1,250).
  6. *T5 a2 deduction:* the V2 change "208.8 → 203.4 Pa/m" is **2.59%**, not 2.7% (logcheck.json).

- `scores_auto.json` — score.py's output before the reviewer's points were added.
- `trials.json` — the lead session's log of each attempt: a summary of the agent's final report, and the harness's wall time,
  tool calls and tokens where they were recorded (the laminar pipe and the jacket only).
- `facts.json` — supporting numbers quoted in the paper from the attempts' reports, each with the exact excerpt.
- `logcheck.json`, `logcheck.py` — the appendix log checker run on the three solver logs the paper discusses (needs the logs).
- `agentcfd_appendix.py` — the appendix script: checks OpenFOAM solver logs for silently skipped solves.
- `summarise.py` — rebuilds `results.json` and `RESULTS.md`, every number in the paper's tables, from the files above.

## Reproduce the tables

    python3 -I summarise.py

This checks every excerpt in `facts.json` against the attempts' reports in `attempts/` and writes `results.json` and
`RESULTS.md`; they should match the copies in this package byte for byte. Python 3, standard library only.

## Check your own runs

    python3 agentcfd_appendix.py log.simpleFoam

prints, for each solved field, how often its solve was skipped and how much the monitored quantity (by default the
pressure gradient of OpenFOAM's mean-velocity source) changed after the first skip.

Licence: the scripts may be used and adapted with attribution to Chmltech Ltd. The agents' reports are reproduced as
written, as data; they are not reviewed engineering documents.
