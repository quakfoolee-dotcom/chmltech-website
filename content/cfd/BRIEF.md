# CFD series: brief for the six post builders (V5.88)

Series: **"CFD series"**, Insights category `process-engineering`, six parts, dated `2026-11-29`, author Quak Foo Lee,
`series={"name": "CFD series", "part": N, "of": 6}`, `cover_label="CFD for process engineers"`.
Theme of the whole series: **CFD that a process engineer at a small or mid-sized company can actually use and trust.**

| Part | Slug (fixed, other parts link to these) | Interactive model (Figure, own script) |
|---|---|---|
| 1 | `what-cfd-is-and-when-it-is-worth-paying-for` | Live 2D lattice Boltzmann flow past an obstacle in the browser; reader changes speed and obstacle shape, watches the wake form. Shared engine `assets/js/cfd-lbm.js` + figure script `assets/js/cfd1.js` |
| 2 | `how-to-read-a-cfd-result-contours-vectors-and-streamlines` | One solved case (solved in OpenFOAM here) shown four ways: contours, vectors, streamlines, line plot; what each view hides. `assets/js/cfd2.js` |
| 3 | `the-cfd-mesh-why-the-same-problem-gives-different-answers` | Coarse, medium, fine (and finer) mesh side by side, answer converging; Richardson extrapolation and GCI. `assets/js/cfd3.js` |
| 4 | `turbulence-models-in-plain-language` | The same case solved with several RANS models (and laminar), against a **measured** value from a published experiment. Prefer a case with published measurements (e.g. backward-facing step, Driver & Seegmiller 1985, reattachment length); a pipe elbow is fine only if you compare with published *measured* loss data and say so. `assets/js/cfd4.js` |
| 5 | `can-you-trust-cfd-checking-it-against-hand-calculations` | CFD pressure drop of the equipment sizing series Part 5 line (1½-in. sch 40, rated flow, same fluid: import from `content/articles/sizing_articles.py` / `sizing_line_article.py`) against the Darcy–Weisbach/Colebrook hand calculation; plus at least one more check (e.g. laminar Hagen–Poiseuille, or a fitting K). `assets/js/cfd5.js` |
| 6 | `buy-outsource-or-build-what-cfd-costs-a-small-company` | Cost and payback calculator: buy a commercial licence, use cloud CFD, outsource to a consultant, or build in-house with open source, against physical testing. Prices researched on the web now, "checked November 2026, US dollars unless marked", each with a source. `assets/js/cfd6.js` |

Series order lines: each part's intro or end says where it sits; Part 1 lists all six. Part 5 links to the equipment sizing
series Part 5 (`sizing-a-line-velocity-pressure-drop-and-pipe-schedule`) and Part 1 to the agitator/jacket posts (Parts 7/6)
where it helps. Say plainly that the 3D fields in those two posts are schematic and that solved versions will come in journal papers.

## Files each builder may write (only these; never edit shared files)
- `content/articles/cfd_partN_article.py` (source; writes `content/articles/<slug>.json`, same dict shape as `sizing_line_article.py`'s `part5()`)
- `content/articles/<slug>.json` (output of the above)
- `content/articles/fig3d/cfdN.html` (figure markup, if you use `fig3d()`)
- `assets/js/cfdN.js`, `assets/css/cfdN.css` (load the CSS with a `<link rel="stylesheet" href="../assets/css/cfdN.css">` at the start of the body; I merge later)
- `assets/data/cfd/partN/*.json` (solved fields/results the browser reads; keep each under ~400 KB, prefer under 150 KB)
- `content/cfd/partN/` (OpenFOAM cases, run scripts, post-processing scripts, logs, a `RESULTS.md` listing every number the article quotes and where it comes from)
- `content/cfd/previews/partN.html` (a self-contained preview for review, see below)
Part 1 also owns `assets/js/cfd-lbm.js`.
Do NOT edit: `insights.html`, `sitemap.xml`, `CHANGELOG.md`, `README.md`, `assets/css/oee.css`, `content/insights/finder.json`, any other post, or run `add_article.py` / `seo_pass.py` / `series_labels.py`. The lead integrates.

## Engineering and honesty rules
- Every number in the article is computed by your scripts (solver output or code), never typed in. `RESULTS.md` traces each.
- Solved means solved: run OpenFOAM v1912 here (`source /usr/share/openfoam/etc/bashrc`; tutorials are not installed, write cases by hand). State the solver, mesh size, models, boundary conditions and convergence (residuals) in the article.
- Workspace is shared by six agents: 2 cores, 7 GB. Keep cases 2D or axisymmetric (wedge), under ~150k cells, serial (one core), each run under ~8 minutes; no `nohup`/background runs left behind; delete big time directories you do not need.
- Validation figures cite published sources (author, year, journal). Do not invent measured data; if unsure of a value, find it with web search and cite it, or do not use it.
- Show the limits: what the simple model cannot tell you.
- Location in any worked example is Vancouver, BC. Canadian spelling (-ize, colour, metre).

## House style (from the owner's past corrections; follow all)
- Equations in LaTeX through `eq()` / `im()` and end the body with `mathjs()` (helpers in `content/articles/sizing_articles.py`).
- Tables and figures span the full text column width, no blank side gaps.
- Figure arrows: a dashed connector meets its arrowhead at the midpoint of the arrowhead's flat base; no arrowheads sitting on corners; no overlapping route legs; right-angle connectors between boxes run face to face.
- Interactive figures run and loop on their own (no play/pause needed), the reader can still pick what to view; a "Compare all" side-by-side view where several cases are compared.
- Fluids drawn as flow (colour fields, streamlines, moving tracers), not dots or blocks.
- Plain, short sentences; headings in the style of the equipment sizing posts; "Key points" list at the end; no figure source lines like "Drawn by the author".
- Static SVG figures in the article must have `role="img"` and a descriptive aria label like the existing posts (`svg()` helper).
- Mobile: figures usable at 380 px wide.

## Preview and self-check before you report
- Write `content/cfd/previews/partN.html`: the article body inside a minimal page that links `../../../assets/css/styles.css`, `../../../assets/css/oee.css`, your CSS and scripts with correct relative paths (rewrite `../assets/` to `../../../assets/`), so it renders when served from the repo root (`python3 -m http.server`).
- Load it in headless Chromium (Python Playwright is installed; browsers in /opt/pw-browsers), at 1280 px and 390 px: no console errors, the figure animates, the controls work, nothing overlaps. Save screenshots to `content/cfd/partN/shots/`.
- Report back: files written, every headline number with its source, solver runs (cells, time, residuals), known weaknesses.
