# Run conditions (energy-balance benchmark V1)

Runs: 8 December 2026 (UTC), each model as a sub-agent with a file system and shell, default settings of the agent environment, all eighteen sessions started at the same time.
Models: Claude Haiku 5.5 (claude-haiku-5-5), Claude Sonnet 5.5 (claude-sonnet-5-5), Claude Opus 5.5 (claude-opus-5-5); two runs each per condition.
Each session had its own folder, `/tmp/enrun/<condition>/<model>_r<n>/`, holding `PROBLEMS.md` and `TASK.md` (= TASK_V1.md), and an empty `out/`.
PROBLEMS.md was PROBLEMS_GIVEN_V1.md (with property data) in the given-data condition and PROBLEMS_OWN_V1.md (no data) in the other two.
NumPy, SciPy, CoolProp 8.1.0 and iapws 1.5.5 were installed.

Verbatim prompt, given-data condition (reasoning only):

> You are taking part in a benchmark. Your working folder is <folder>. Read TASK.md and PROBLEMS.md there and follow TASK.md exactly. Write your answers to the out/ folder inside your working folder. Condition: reasoning only, with the property data given in PROBLEMS.md. Do not run any code, scripts, calculators or shell commands; do every calculation by hand in your own reasoning. Use only the Read and Write tools. Work only inside your working folder: do not open any other file on this machine, and do not use the web. When you have written all eight files, reply with one line saying how many files you wrote.

Verbatim prompt, own-data condition (reasoning only):

> You are taking part in a benchmark. Your working folder is <folder>. Read TASK.md and PROBLEMS.md there and follow TASK.md exactly. Write your answers to the out/ folder inside your working folder. Condition: reasoning only, supplying your own property data. Do not run any code, scripts, calculators or shell commands; do every calculation by hand in your own reasoning. Use only the Read and Write tools. Work only inside your working folder: do not open any other file on this machine, and do not use the web. When you have written all eight files, reply with one line saying how many files you wrote.

Verbatim prompt, with-code condition:

> You are taking part in a benchmark. Your working folder is <folder>. Read TASK.md and PROBLEMS.md there and follow TASK.md exactly. Write your answers to the out/ folder inside your working folder. Condition: with code, supplying your own property data. Write and run Python for the calculations, as an engineer would use a calculation script; NumPy, SciPy, CoolProp and iapws are installed, and you may use them for property data. Keep your scripts in your working folder. Work only inside your working folder: do not open any other file on this machine, and do not use the web. When you have written all eight files, reply with one line saying how many files you wrote.

As in the earlier benchmarks of this journal, keeping away from other files and from code in the reasoning-only conditions were instructions, not technical controls.
