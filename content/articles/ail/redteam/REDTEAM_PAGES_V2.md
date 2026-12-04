# Red-team QA: AI Leadership series pages and scorecard (V2)

Date: 2026-12-04. Reviewer: independent red-team pass. No site files were edited.

Scope: the 8 built posts under `post/` and `ai-leadership-scorecard.html`, tested at 1440, 900 and 390 px. I used Playwright with Chrome at `/usr/bin/google-chrome`, served the pages with an in-process `ThreadingHTTPServer`, and blocked clarity.ms, cloudflare, googleapis and gstatic.

Scripts and raw results are in `/home/claude/qa_redteam/`:
- `phase_a.py`: errors, overflow, links, screenshots. Results in `phase_a.json`.
- `phase_svg.py`: SVG geometry. Results in `phase_svg.json`.
- `phase_b.py`: the eight tools and accessibility. Results in `phase_b.json` and `phase_b.out`.
- `phase_c.py`: the scorecard. Results in `phase_c.json` and `phase_c.out`, plus `C_report_*.pdf`.
- Screenshots are in `/home/claude/qa_redteam/shots/`.

## Summary

| Severity | Count |
|---|---|
| Must fix | 1 |
| Should fix | 9 |
| Minor | 13 |

### What passed
- **JS errors.** There were none on any page at any width. The only console errors were the blocked Google Fonts and Turnstile requests, which is expected.
- **Page overflow.** No horizontal page overflow at 1440, 900 or 390 px (`scrollWidth == clientWidth` on every page). Wide figures scroll inside `.fig-body` as designed.
- **Internal links.** All of them resolve: 91 to 128 links per page, checked with clean URLs mapped to `.html`. The only anchors not found were the site-wide `../insights#cat=…` hash filters, which are filters and not real anchors.
- **Series box and next/previous links.** Correct on all 8 parts: Part 1 has no previous link, Part 8 has no next link, and every link points to the right neighbour. The series box marks "this article" correctly. The static HTML has no "coming soon" text.
- **Part 3 calculator.** It matches the article tables exactly.
  - Quote preset: $650 running, +$2,470 net, 2.6 months, $14,150 year one, +$82,570 over three years.
  - Order preset: +$1,431 net, 5.3 months, $15,460 year one.
  - Table 4 rows at 30/45/60/75/90% all match: $1,660 / 3.8 months / $53,410 through $3,280 / 1.9 months / $111,730.
  - Both pilots together come to $29,610, matching the text.
- **Part 8 presets.** They give the decisions in Table 3: Quote is Scale, Order entry is Fix, Email tidy-up is Stop.
- **Part 7 picker.** I ran all 240 combinations of the five selects. It never suggests level 5, and never level 1. The results were 196 at level 2, 36 at level 3 and 8 at level 4.
- **HTML injection.** I typed `<b>x</b><img src=x onerror=…>` into the Part 2 use-case name, the Part 4 company, lead and tools fields, and the Part 8 measure name. It is escaped everywhere and the handler never fired. The Part 2 SVG `<title>` uses `textContent`, so it is safe.
- **Scorecard.**
  - The best answers give 100 (Leading), with no priorities and a "keep / retake" plan.
  - The worst answers give 0 (Starting) with 24 actions.
  - All "Not sure" gives 0 (Starting). It shows the "24 answers you were not sure about" note, and every priority is prefixed "Find out, then:".
  - Mixed answers give 35, n/a answers 36 and middle answers 38.
  - Every priority link and every URL in the report text resolves to an existing file. All 24 action links were checked.
  - `ChmlReportText()` and `ChmlALTest.pdf()` / `ChmlReportPdf()` build without error: 2 to 4 pages, 66 to 86 KB.
  - The PDF survives a unicode or HTML name and company (the file name came out as `Chmltech_AI_Leadership_Cafe_Co_script.pdf`).
  - "Start again" resets the state.
- **Accessibility basics.**
  - Every input and select in every tool has a label or aria-label. The only unlabelled one on the scorecard is the honeypot checkbox, which is `aria-hidden` and has `tabindex=-1`.
  - Every result area has `aria-live="polite"`, and the copy message has `role=status`.
  - Focus is visible everywhere: a 3px solid #0a9ad8 outline on radios, ranges, buttons and scorecard options.
  - Radios work with the arrow keys, ranges with the arrow keys, and the wizard opens with Enter.
- **Read times.** They are plausible, at roughly 230 words per minute. For example, Part 1 has 3,357 words and says 14 minutes; Part 8 has 1,995 words and says 9 minutes.
- **Headings.** Logical on every page: H1, then H2, then H3, with no skipped levels.

## Findings

| ID | Page | What I did | What happened | Expected | Severity | Suggested fix (file and change) |
|---|---|---|---|---|---|---|
| RT-01 | Part 1 (#ail1-check) | Answered "Not yet" or "Discussed" on all five decisions | "Settle next" lists "Part 4: AI governance (coming soon)", "Part 5: … (coming soon)" and "Part 7: … (coming soon)" as plain text with no link, although all eight parts are published. Screenshot: `shots/B_1_390.png` | Links to Parts 4, 5 and 7, with no "coming soon" | **Must fix** | `content/articles/ail/p1.py` line 239 (`var PARTS=[…]`; the same text is in `assets/js/ail1.js` line 5): set the Part 4, 5 and 7 entries to `['Part 4: AI governance','ai-governance-for-small-businesses.html']`, `['Part 5: Leading your people through AI change','leading-your-people-through-ai-change.html']` and `['Part 7: Managing people and AI agents','managing-a-hybrid-team-of-people-and-ai-agents.html']`. Better still, generate the list from `SLUGS`/`PUBLISHED` in `ailcommon.py` so it cannot go stale again. |
| RT-02 | Part 8 (#ail8-dash) | Order entry preset; cleared the "Actual" cell for "Order-line errors" (lower is better) | A blank cell is read as 0, so the row shows "Target met 150%" | A blank actual should be "No data" and left out of the decision | Should fix | `p8.py` line 148 `prog()` and line 150 `calc()`: if `r[4]===''` (or baseline or target is blank), show a neutral "Enter actual" tag and skip the row in `ps`. |
| RT-03 | Part 8 | Quote preset; set "Hours to quote" actual to 500 (much worse than the 48 h baseline) | The decision says "the measures have moved only **-182%** of the way to target"; with negative actuals it said -196%. One bad row also wipes out three met targets | The average should not go negative; the text should never show a negative percentage | Should fix | `p8.py` line 154: use `Math.max(0,Math.min(b,1))` in the `avg` reduce. In the Stop text, show `Math.max(0,…)`, or say "measures went backwards" when any `p<0`. |
| RT-04 | Part 8 (text vs tool) | Compared the rule in the KPI card (Table 2) with the paragraph under the dashboard and with the code | Three different rules. Table 2: "Scale if … met **at or under budget**; fix if most are close; **stop if none moves**". Paragraph: "cost within about 10% of budget … Stop when little has moved". Code: Scale needs every measure met, use of at least 70% and cost no more than budget × 1.1; Stop if average progress is under 50%. Every measure at 40% progress gives **Stop** although all of them moved (contradicts "stop if none moves"). Use of at least 70% is not stated anywhere | One rule, stated the same way in Table 2, the paragraph and the code, including the use threshold | Should fix | `p8.py` line 30: change Table 2 to "Scale if every target is met, use is at least 70% and cost is within 10% of budget; fix if measures are at least halfway there; stop if they have moved less than halfway". Put the same thresholds (70% use, 10% budget, 50% progress) into the paragraph after the dashboard. |
| RT-05 | Part 8 | Set budget to 0 and cost to 5000; set use to 150 | With budget 0 the result is **Scale** with "cost is within 10% of budget". Use of 150% is accepted and reported as "use is 150%" | Budget 0 should be "no budget set"; use should be clamped to 0–100 | Should fix | `p8.py` lines 152–156: if `!bud`, drop the cost reason (or say "no budget set") instead of claiming "within 10%"; clamp `use` with `Math.min(100,Math.max(0,use))`. A blank use reads as 0 ("use is only 0%"); treat blank as unknown. |
| RT-06 | Part 8 at 390 px | Opened the dashboard on mobile. Screenshot: `shots/B_8_390.png` | The table needs sideways scrolling (`min-width:620px`). The Baseline, Target, Actual and Progress columns are off-screen with no hint, and the "Better if" select is cut to "Lo"/"Hi" | Users can see each row's status without discovering a hidden scroll | Should fix | `assets/css/ail.css`: under 600px, stack each row as a card (`display:grid` on `tr`) or add a "Scroll sideways" hint as the figures have. Change the select labels to "Lower"/"Higher" and set `min-width:96px` on that column. |
| RT-07 | Part 2 (#ail2-mx) | Gave all 8 use cases value 5 and feasibility 5 | The circles are spread 26 px apart, so cx runs from 278 to 460 with `viewBox` 0 0 420 420 and the chart's right edge at 404. Circles 7 and 8 are cut off and 6 sits on the edge. Screenshot: `shots/B_2_samepoint.png` | All points stay inside the plot | Should fix | `p2.py` line 179: lay coincident points out in a small grid or circle around the cell centre (for example 2 columns × 4 rows with 22 px spacing), and clamp cx and cy to `[X0+12, X1-12]` and `[Y0+12, Y1-12]`. |
| RT-08 | Part 6 (#ail6-uhp) | Swept every combination: 625 slider sets × 4 company sizes | 32 combinations with "how often" ≤ 2 and "how deep" ≤ 2 recommend **Hire** with the reason "the work is constant and deep". For example: how often 1, how deep 1, how central 5, how soon 5, 100 staff. In 15 combinations two options are both labelled "Best fit" but only one is recommended | Never recommend hiring for rare, shallow work, and never contradict the reasons. Break ties, or say "Either" | Should fix | `p6.py` line 155: require `F>=3 && D>=3` for Hire to win (for example `if(F<3\|\|D<3)hi-=4`). Line 162: build the Hire reasons from the actual inputs. In `lab()`, label only `sc.indexOf(mx)` as "Best fit" and any tied score as "Also a fit". |
| RT-09 | Part 7 figure at 390 px | Rendered the swim-lane on mobile. Screenshot: `shots/S_7_fig0_390.png` | The figure's viewBox is 1058 wide but the mobile figure body is fixed at 600 px, so the scale is 0.57. Box text renders at **6.5 px** and the legend at 6.8 px, which is unreadable even though it scrolls. Other figures are 760 wide and render at 8.7–9.5 px | Text at least about 9 px on mobile | Should fix | `assets/css/ail.css` (or `p7.py`): give this figure a wider mobile width, for example `.ail figure.wide .fig-body svg{min-width:840px}`, with a class set in `fig_flow()`. Alternatively, split the legend onto two lines and bump the box text to 12.5 px. |
| RT-10 | Part 3 figure (stage gates) | Looked at a 3× screenshot: `shots/S_3_fig0_x3.png` | The "Gate" labels are drawn at `gx-3` and their left edge touches the right border of the Pilot and Scale boxes (under 1 unit clear). Only 2 of the 3 arrows are labelled "Gate", but the figure's aria-label says "Three stage gates" | Labels clear of box borders; labels match the description | Should fix | `p3.py` lines 102–106: centre the label on the arrow (`txt(gx-3, y+30, …)` becomes `txt(gx-3, y+28, …)`, which gives clear space if `gap>=34`). Either label all three arrows ("Start", "Gate", "Gate") or change the aria-label and caption to "two stage gates". |
| RT-11 | Part 7 swim-lane arrows | Measured the arrowheads against the box edges with the geometry script (`phase_svg.json`) | Routing is correct: right face to left face, right angles only, no line crosses any text. But every arrowhead tip stops 1.0 unit short of the target box's left edge; the box stroke covers 0.65, leaving a 0.35-unit gap. It is barely visible, but the owner is picky about arrowheads touching | Tip touches the border | Minor | `p7.py` line 54: `tip = ex - 1` becomes `tip = ex - 0.65` (half the 1.3 stroke) or `tip = ex`. |
| RT-12 | Part 1 figure 1 (10-20-70) | Geometry check | "Technology and data" has only 1.7 units of padding inside the 20% bar | At least 4 units of padding | Minor | `content/articles/ail/p1.py`, 10-20-70 figure: set that label to 12 px, or split it onto two lines ("Technology" / "and data"). |
| RT-13 | Part 2 chart | Read the contrast of the marker numbers | The "Big bet" circle fill #e9a23b with white 12 px bold numbers has 2.2:1 contrast | At least 3:1 for the numbers | Minor | `p2.py`: give Big bet circles the fill `#b86f00` (or dark numbers on amber). The quadrant label colour #8a5300 is fine. |
| RT-14 | Part 2 at 1440 | Viewed the tool screenshot `shots/A_2_1440_01_section_calc.png` | The chart column is about 290 px for a 420-unit viewBox, so the axis and quadrant labels render at about 8–9 px | Readable chart text at desktop width | Minor | `assets/css/ail.css` `.ail-mx-grid`: change `grid-template-columns` to `minmax(340px,1fr) 1fr`, or raise the SVG font sizes to 14. |
| RT-15 | Part 2 | Typed only spaces as a use-case name | The summary shows "1. ;" as an empty entry and the point is still plotted | Treat whitespace-only names as empty | Minor | `p2.py` input handler: store `t.value.trim()` for the check (`if(!r[0].trim())return`). |
| RT-16 | Part 3 | Set every input to 0 | The net result shows "+$0", and a $1/month net shows "500.0 months" payback | "$0" without a sign; payback over 36 months shown as "Over 3 years" | Minor | `p3.py` update(): use `net>0?'+':''` for the sign; if `one/net>36`, put "Over 3 years". |
| RT-17 | Part 4 policy builder | Typed the lead as "sam lee (operations)" | The sentence start becomes "Sam lee", but mid-sentence it stays "sam lee" | Fine as built; the risk is with users who type a lowercase name | Minor | Optional: add a placeholder hint "Name or role, e.g. Priya Shah or the Operations Manager". |
| RT-18 | Part 4 figure vs builder | Compared the Red list in the figure with the policy text | The figure's Red box includes "Health, payroll" but the generated policy's Red clause does not | The same Red examples in both | Minor | `p4.py`: add "health or payroll records" to the Red sentence in `build()`. |
| RT-19 | Part 5 (#ail5-adk) | Set every slider to 4 | "All stages are strong" (the rule treats 4 or more as strong; 3 is stuck). The rule is not stated in the tool text | State the threshold | Minor | `p5.py` intro: add "A stage scoring 3 or below is where you are stuck." |
| RT-20 | Scorecard | Answered "Not sure" on s4 | The priority reads "Find out, then: take ownership: sponsor AI yourself…", with two colons and awkward lowercasing | Clean wording | Minor | `assets/js/ai-leader.js` `finish()`: for unsure answers render `'Find out first. ' + a.t`, or change the s4 title to "Sponsor AI yourself and name an owner per use case". |
| RT-21 | Scorecard | Checked the area-to-part mapping | "Data, processes and tools" is labelled "Parts 2 and 7", but none of its four actions (d1–d4) link to Part 2 or Part 7. They go to Data strategy, Process documentation, the AI Tools Landscape and the Cyber Readiness Assessment | The label matches the links, or one action points to Part 7 | Minor | `ai-leader.js` AREAS: change `part` to "Part 2 and related guides", or link d2 to P2 and d3 to P7. |
| RT-22 | Scorecard PDF | Entered the name `<b>Zoë</b> 李` | The PDF shows the literal "<b>Zoë</b> ," (the CJK character is stripped by `pdfTxt`, leaving a stray space). It is safe, with no injection, but untidy. Rendered pages: `shots/C_pdf_unicode-1.png` | Clean header | Minor | `ai-leader.js` makePdf(): put the name through `.replace(/<[^>]*>/g,'')`, and collapse spaces after `pdfTxt` (`.replace(/\s+,/g,',')`). |
| RT-23 | Scorecard, best case | Got 100 (Leading) with no gaps | The booking panel still says "Confirm the two or three use cases worth starting with" | Copy that fits a leader with no gaps | Minor | `content/gen/ai_leader_page.py`: optional softer copy, or hide the bullets when `acts.length===0`. |

### Notes, not findings
- The insights hash filter links (`../insights#cat=…`) are site-wide JS filters, not missing anchors.
- The status colours meet WCAG at the sizes used:
  - Stop and "Less suited" red #c8553d is 4.35:1 at 23–26 px bold, which counts as large text.
  - Teal #0e7f78 is 4.85:1.
  - Fix amber #9a5a00 is 5.47:1.
  - The Part 8 tags are 5.0–5.6:1.
  - The scorecard's "Experimenting" #C27712 is 3.53:1 and is only used for the large heading and the bars.
- The Part 5 productivity curve's diagonal lines are a line chart, so the right-angle rule doesn't apply there. The "Team output" text-outside-viewBox flag was a false positive caused by the rotated label.

## Key screenshots
- Part 1 stale "coming soon" (RT-01): `/home/claude/qa_redteam/shots/B_1_390.png`
- Part 2 points clipped (RT-07): `/home/claude/qa_redteam/shots/B_2_samepoint.png`
- Part 3 gate labels (RT-10): `/home/claude/qa_redteam/shots/S_3_fig0_x3.png`
- Part 7 swim-lane, desktop 3× and mobile (RT-09, RT-11): `/home/claude/qa_redteam/shots/S_7_fig0_x3.png`, `/home/claude/qa_redteam/shots/S_7_fig0_390.png`
- Part 8 dashboard on mobile (RT-06): `/home/claude/qa_redteam/shots/B_8_390.png`
- Scorecard results: `/home/claude/qa_redteam/shots/C_result_best_1440.png`, `C_result_worst_1440.png`, `C_result_notsure_1440.png`, `C_result_mixed_390.png`
- Scorecard PDF pages: `/home/claude/qa_redteam/shots/C_pdf_notsure-1.png` to `-4.png`, and `C_pdf_unicode-1.png`
- Full pages at each width: `/home/claude/qa_redteam/shots/A_<part>_<width>_full.png`; every tool at 390 and 900 px: `B_<part>_<width>.png`
