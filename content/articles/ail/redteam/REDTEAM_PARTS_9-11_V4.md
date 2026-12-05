# Red-team check: AI Leadership Parts 9–11 (V4, 2026-12-04)

Each factual claim was checked against its source (fetched 4 December 2026). Each page was checked in Chrome at 1366 px and 390 px.

## Facts
| # | Claim | Source | Result |
|---|---|---|---|
| F1 | Moffatt: chatbot said submit within 90 days of ticket issue; policy page said no requests after travel; "remarkable submission"; $650.88 + $36.14 + $125 = $812.02 | CRT decision paras 14–17, 27–29, 40–46 | Confirmed |
| F2 | Moffatt is a small-claims decision, not binding on courts | Tribunal type: Small Claims | Confirmed; worded as such |
| F3 | KPMG: 34% willing to trust AI, 75% say regulation is needed, Canada 42nd of 47 on trust | KPMG Canada page and media release | Confirmed |
| F4 | AIDA died in January 2025; the June 2026 strategy relies on existing laws | Baker McKenzie, Miller Thomson | Confirmed |
| F5 | Bill C-36 introduced 15 June 2026; it would replace PIPEDA Part 1 with the PPCDA | Miller Thomson, Fasken | Confirmed |
| F6 | PIPEDA 4.1.3: stay accountable; contractual or other means for comparable protection | OPC 2009 guidelines and consultation pages | Confirmed |
| F7 | Quebec s.17: privacy impact assessment before communicating outside Quebec (other provinces included); written agreement | McCarthy, BLG, LégisQuébec | Confirmed |
| F8 | Competition Bureau: no "AI exception"; AI claims need substantiation; chatbot answers on prices and terms must be accurate; labels alone may not be enough | BLG on the Bureau's 23 Sep 2026 submission | Confirmed |
| F9 | ISED transparency consultation 23 Jul to 23 Sep 2026, covering AI content, interactions and incidents | BLG | Confirmed |
| F10 | Voluntary code (27 Sep 2023), six outcomes | ISED release, OECD.AI | Confirmed |
| F11 | Privacy regulators: generative AI is not outside current law | OPC principles (7 Dec 2023) | Confirmed |
| F12 | PIPEDA breaches: report if real risk of significant harm, notify, record all breaches | OPC guidance | Confirmed |
| F13 | OpenAI does not train on business and API data by default | OpenAI business data page | Confirmed; given as one example only |
| F14 | Cyber Centre top 10 AI actions | ITSAP.10.049 actions 7 and 8 | First draft paraphrased loosely; reworded to match the source |
| F15 | Gartner: at least 30% of gen AI projects abandoned after proof of concept by end of 2025; four reasons | Gartner release (29 Jul 2024) | Confirmed |
| F16 | 19.2% of businesses used AI (Q2 2026) | Statistics Canada | Confirmed |
| F17 | 12% formally integrated, 8% of SMEs | CPA Ontario summary of the strategy | Confirmed; attributed to CPA Ontario |
| F18 | Ontario: AI disclosure in job postings for employers with 25+ staff, from 1 Jan 2026 | Osler (also in Part 6) | Confirmed |
| F19 | BDC LIFT: $25,000 to $5 million | BDC (also in the econ series) | Confirmed |

## Pages and tools
| # | Finding | Fix |
|---|---|---|
| P1 | Part 11 stage figure clipped on the right; two titles overflowed their boxes | Widened the figure (840 px), adjusted box width and font size; arrows run from right face to left face, arrowheads touching |
| P2 | Vendor scorecard "Start blank" named only two of three tied options | All options within 3 points are listed |
| P3 | Maturity check "Just starting" listed all six blocks as holding back | Shows "every block is at the same level" |
| P4 | Part 9 text claimed raising the cost weight alone puts the add-on ahead (it does not) | Text now matches the tool: fit and accuracy at 1, cost at 3 gives too close to call |
| P5 | Case timeline: Part 11 said "twelve months after first pilots" | Changed to about six months, consistent with Parts 8–10 |
| P6 | Part 8 called itself the last part; series box said "eight parts" | Part 8 now says core eight plus three optional parts, and links to Part 9; the series box shows eleven |
| P7 | Series card labels elsewhere still said "of 8" (series_labels.py did not match clean URLs) | Script fixed; labels refreshed site-wide |
| P8 | No horizontal overflow on phones; no console errors; tool presets give the expected results | — |
