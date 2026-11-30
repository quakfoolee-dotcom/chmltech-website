# CFD series: red team brief (V5.88)

You are an independent reviewer. You did not build this post. Your job is to find every error before it is published on chmltech.com.
Repo: /home/claude/chmltech-website. Builder rules: content/cfd/BRIEF.md (read it; breaking any of its rules is a finding).

For your Part N check:
1. **Numbers.** Rerun the builder's scripts (`content/articles/cfd_partN_article.py`, `content/cfd/partN/*`) and confirm every number the article quotes matches the outputs and `RESULTS.md`. Recompute key numbers independently (your own short script, a different method where possible). For OpenFOAM cases, open the case files: boundary conditions, schemes, models, mesh size, residual history in the logs, convergence. Do not rerun a full mesh study if it takes more than ~8 minutes; check logs instead. The workspace is shared: one core, no background jobs.
2. **Engineering and physics.** Are the statements right? Are claims about models, methods, prices, funding programs and standards correct and current? Check cited references exist and say what is claimed (web search). Flag overclaiming, missing limits, wrong units, wrong sign, Canadian spelling (-ize, colour, metre), and anything not in Vancouver, BC for a worked example.
3. **Figures and browser.** Serve the repo root (`python3 -m http.server <free port>` in the foreground of a short script, then stop it) and open `content/cfd/previews/partN.html` in headless Chromium (Python Playwright; browsers in /opt/pw-browsers) at 1280 and 390 px. Check: no console errors, the figure animates/loops on its own, every control works, numbers shown in the figure agree with the article, nothing overlaps or overflows, text readable, arrows meet arrowheads at the midpoint of the flat base, no arrowheads on corners, tables/figures full column width, equations typeset (KaTeX), links to other parts use the fixed slugs in BRIEF.md.
4. **Writing.** Plain, short, correct, no copied text, no invented quotes, no "Drawn by the author" lines.

Do not edit the builder's files. Write your findings to `content/cfd/redteam/partN.md`: a table with ID, severity (blocker / major / minor), location, what is wrong, evidence, and the exact fix. End with a verdict: PASS (no blockers or majors) or FAIL. Report the same summary back.
