# Process description to PFD benchmark — Chmltech Online Journal, Vol. 106, Issue 38

Companion files for *From Process Description to PFD: Can Claude Turn a Narrative into a Correct Flowsheet?*

| File | What it is |
|---|---|
| `narratives_V1.json` | The eight process descriptions (P1–P8). P7 and P8 each contain one deliberate gap. |
| `TASK_V1.md` | The task given to every agent: rules, unit types and tag prefixes, output format. |
| `references_V1.json` | Reference flowsheets: units, streams (as edges), recycle loops, and for P7/P8 the gap region excluded from scoring. |
| `reference_packages/` | The references written in the task's output format. |
| `answers/<model>_r<n>/P1.json … P8.json` | The 48 flowsheets returned by Claude Haiku, Sonnet and Opus 5.5 (two runs each), unedited. |
| `score_V1.py` | Scoring: unit matching, stream recall/precision, recycle loops, format checks, Weisfeiler–Lehman similarity, gap handling. `python score_V1.py answers/opus_r1` |
| `scores_V1.json` | All scores as used in the paper. |
| `render_V1.py` | Draws a PFD as SVG from a flowsheet JSON with Graphviz block shapes. `python render_V1.py answers/haiku_r2/P6.json p6.svg` |
| `render_drawio_V2.py` | Draws a PFD as an editable draw.io file with process-equipment symbols. `python render_drawio_V2.py answers/haiku_r2/P6.json p6.drawio`, then open in draw.io (File > Export as for SVG/PNG/PDF). |
| `answers_drawio/<model>_r<n>/P1.drawio … P8.drawio` | All 48 agent flowsheets as draw.io PFDs. |
| `pfd_sheet_V3.py`, `p6_sheet_V3.py` | Drawing kit for an engineering PFD sheet (frame, title band, equipment symbols, service-coloured lines, stream diamonds, battery-limit arrows, legend, notes, title block) and the P6 sheet of Figure 1; writes the same drawing as .drawio and .svg and checks it against the agent's JSON (`sheet_check_V3.py`). `python p6_sheet_V3.py .` |
| `appendix_sheets_V3.py` | Appendix A: P1-P5, P7 and P8 drawn as engineering sheets from Haiku run 2 (P6 is Figure 1); each sheet is checked against the agent's JSON by `sheet_check_V3.py` before it is written. `python appendix_sheets_V3.py .` |
| `sheet_check_V3.py` | The drawing check used by `p6_sheet_V3.py` and `appendix_sheets_V3.py`: every stream id of the agent's file drawn exactly once and nothing else; each line starts on the symbol of the stream's source and ends on the symbol of its destination (or a battery-limit arrow), with end points typed by hand and unit positions read from the symbols drawn; every unit drawn once with a call-out showing its JSON name (line breaks only). It does not follow a line between its ends; connections were also checked by eye. |
| `validate_scorer_V1.py`, `validation_V1.json` | Validation of `score_V1.py` (run unchanged): references score 100%; 24 planted single errors in Haiku run 2 (P1-P6) all lower a score; replacing all names and tags changes nothing; known blind spots (same-group units exchanging places in P2, P3, P4; P8 hot-air stream deleted) are not detected; name audit of all 342 unit matches in the 36 complete-description flowsheets; the open questions that set each automatic gap flag. `python validate_scorer_V1.py` |
| `run_records/runs_V1.json` | What survives of the session records: file times of the task copies and the eight outputs of each session (answers/ are byte-identical copies), the wall times and tool-call counts reported from the run records (not archived), and what was not kept (transcripts, model identifiers, file-access logs). |
| `run_records/sonnet_r1_helper_gen.py` | The one surviving helper script an agent wrote outside its folder (found as /tmp/gen.py); run in an empty folder it reproduces Sonnet run 1's eight files byte for byte. Kept as found; not part of the benchmark code. |
| `gaps_sheet_V3.py` | Figure 3: what the six runs drew at the P7 and P8 gaps, as sheet-style details; checks the grouping of runs against the agents' JSON. `python gaps_sheet_V3.py .` |

Requirements: Python 3; SciPy for `score_V1.py`; the Graphviz `dot` program for `render_V1.py` and `render_drawio_V2.py`.

Agent prompt (identical for all six sessions, model and folder aside; the files it names, TASK.md and narratives.json, are the files shipped here as TASK_V1.md and narratives_V1.json, renamed when packaged and otherwise byte-identical): "You are a process engineer taking part in a benchmark. Your working folder is <folder>. Read TASK.md and narratives.json in that folder and follow TASK.md exactly: write the eight files out/P1.json to out/P8.json inside that folder. Rules for this test: work only inside that folder; do not open, list or search any other file or folder on this machine; do not use the web. You may use the shell (for example to check that your JSON parses). When finished, reply with one short paragraph saying the files are written and noting anything you found unclear."

## Changelog
- V4 (8 Dec 2026, with paper Draft V5, after the red-team review): drawing check made real (`sheet_check_V3.py`; end points against unit positions, units and call-outs complete, JSON names with line breaks only) in `p6_sheet_V3.py` and `appendix_sheets_V3.py` (V3.4); sheets A3 and A5 now show the agents' full unit names, A3's note no longer calls the towers packed, A5's methanol product leaves the top of the refining column; Figure 3 (`gaps_sheet_V3.py` V3.4) says 'description' instead of 'brief', its legend says what the colours mean in the agents' files, and its code also checks that every drawn drum outlet is labelled as assumed; kit `pfd_sheet_V3.py` V3.4 writes arrow-head markers in sorted order (byte-reproducible builds; drawing and defaults unchanged); added `validate_scorer_V1.py` with `validation_V1.json` and `run_records/`. Answers, references and scores unchanged (`score_V1.py` re-run on all six folders: identical to `scores_V1.json`). Figure 1 unchanged.
- V3.3 (Dec 2026): P7 and P8 appendix sheets centred on the sheet (kit: shift_start/shift_end).
- V3.2 (Dec 2026): Appendix A added: all eight processes as engineering sheets (`appendix_sheets_V3.py`); drawing kit gains pump, compressor, blower, column, tank, bin, filter press, dryer, box furnace, evaporator, agitated vessel and gap-box symbols, defaults unchanged.
- V3.1 (Dec 2026): Figure 3 redrawn as sheet-style details (`gaps_sheet_V3.py`); kit gains optional text and diamond sizes and an orange 'assumed' line service; the 'illustrative, not for design' stamp removed from both drawings.
- V3 (Dec 2026): added the engineering-sheet drawing kit and the P6 sheet used as Figure 1.
- V2 (Dec 2026): added `render_drawio_V2.py` (draw.io PFDs with process-equipment symbols) and draw.io files for all 48 flowsheets.
- V1 (Dec 2026): first issue with the paper.

- Dec 8 2026, at integration: the paper is published as Vol. 106, Issue 38 (built as Issue 36; Issues 35 and 36 went to other papers first). References to the series papers renumbered 35-38 to 37-40; files the agents saw are unchanged. No result changed.
