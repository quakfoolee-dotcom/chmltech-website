# Agent CFD trial (Journal Vol. 106, Issue 28)

- `tasks/` — five plain-language briefs, easy to hard (laminar pipe; lid-driven cavity Re 1000; turbulent backward-facing step; rough turbulent pipe for line sizing; half-pipe jacket heat transfer). Each ends with the same working rules and the `answer.json` fields.
- `reference.json` — reference answers, their sources on this site, and the error bands (%) for excellent / acceptable / poor.
- `rubric.md` — scoring rubric, fixed before any trial ran.
- `score.py` — scores `answer.json` against `reference.json`, checks solver logs for silently skipped solves, flags hand checks, mesh studies and site-value hits, and adds reviewer process points from `review.json`.
- `TRIALS.md` — how the subject agents are launched and logged.
- `summarise.py` → `results.json`, `RESULTS.md` (every number in the paper); `facts.json` (excerpts from the attempts' reports); `logcheck.py` → `logcheck.json`; `agentcfd_appendix.py` (the paper's appendix script); `make_zip.py` (the download package, with `README_download.md`); `verify_numbers.py` (checks every number in the paper text).
- `REVIEW.md`, `scores.json` — the independent reviewer's summary and the final scores; `trials.json` — the lead's log.
Status: 15 attempts run and reviewed (Dec 5 2026); paper Vol. 106, Issue 28 (content/journal/proc/paper_v106_i28.py).
