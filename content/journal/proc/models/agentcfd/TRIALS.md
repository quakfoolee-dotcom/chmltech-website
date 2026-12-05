# Running the subject-agent trials (for the lead)

The builder fork cannot spawn agents, so the trials must be launched by the lead session. Everything below is ready.

1. For each task `T1_laminar_pipe` … `T5_halfpipe` and attempt `a1`, `a2`, `a3`: create the empty folder
   `/home/claude/agentcfd-trials/<task>/<attempt>/`.
2. Launch one fresh **general-purpose** agent per attempt (not a fork, so it has no memory of this site or conversation). Its prompt is the
   task file `tasks/<task>.md` with `{FOLDER}` replaced by that folder path, plus nothing else. Background, at most two at a time
   (the machine has 2 cores); T5 is the heaviest — run it alone.
3. When an attempt finishes, record in `trials.json` (list of objects): `task`, `attempt`, `started_utc`, `finished_utc`, `duration_ms`,
   `tool_uses`, `tokens` (from the harness's completion notice), `status` (completed / stopped / failed), and the agent's final message verbatim
   in `final_message`. Do not edit anything in the attempt folder.
4. After all attempts: `python3 score.py /home/claude/agentcfd-trials` writes `scores.json` (answer grades and automatic log checks).
   The reviewer then writes `review.json` in each attempt folder per `rubric.md` (process points with evidence, flags), and re-runs `score.py`.
5. Budget: 15 attempts. If time forces it, T5 may have fewer attempts — the paper must say so.

Rule-breach check: each brief forbids reading the site repo, other trial folders and the web. After the trials, check each attempt's files and
report for site values (`score.py` lists hits against known site numbers) and, where the harness exposes it, the agent's tool log.
State in the paper what could and could not be verified.
