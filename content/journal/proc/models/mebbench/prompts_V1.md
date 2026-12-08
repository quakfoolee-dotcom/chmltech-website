# Run conditions (mass-balance benchmark V1)

Runs: 8 December 2026 (UTC), each model as a sub-agent with a file system and shell, default settings of the agent environment, all twelve sessions started at the same time.
Models: Claude Haiku 5.5 (claude-haiku-5-5), Claude Sonnet 5.5 (claude-sonnet-5-5), Claude Opus 5.5 (claude-opus-5-5); two runs each per condition.
Each session had its own folder, `/tmp/mebrun/<condition>/<model>_r<n>/`, holding `PROBLEMS.md` (= PROBLEMS_V1.md) and `TASK.md` (= TASK_V1.md), and an empty `out/`.
NumPy 2.5.3 and SciPy 1.18.1 were installed.

Verbatim prompt, reasoning-only condition (`<folder>` replaced by the session's folder):

> You are taking part in a benchmark. Your working folder is <folder>. Read TASK.md and PROBLEMS.md there and follow TASK.md exactly. Write your answers to the out/ folder inside your working folder. Condition: reasoning only. Do not run any code, scripts, calculators or shell commands; do every calculation by hand in your own reasoning. Use only the Read and Write tools. Work only inside your working folder: do not open any other file on this machine, and do not use the web. When you have written all seven files, reply with one line saying how many files you wrote.

Verbatim prompt, with-code condition:

> You are taking part in a benchmark. Your working folder is <folder>. Read TASK.md and PROBLEMS.md there and follow TASK.md exactly. Write your answers to the out/ folder inside your working folder. Condition: with code. Write and run Python for the calculations, as an engineer would use a calculation script; NumPy and SciPy are installed. Keep your scripts in your working folder. Work only inside your working folder: do not open any other file on this machine, and do not use the web. When you have written all seven files, reply with one line saying how many files you wrote.

As in the earlier benchmarks of this journal, keeping away from other files and from code in the reasoning-only condition were instructions, not technical controls.

## Set B (M8-M12)

Set A (M1-M7) was solved without error by all twelve sessions, so a harder set B was written, solved for its references and run the same day with the same models, conditions and prompts. Each set-B session had its own folder `/tmp/mebrunB/<condition>/<model>_r<n>/` holding `PROBLEMS.md` (= PROBLEMS_B_V1.md) and `TASK.md` (= TASK_B_V1.md). The prompts were the two above with "/tmp/mebrunB/..." as the folder and "all five files" in place of "all seven files".
