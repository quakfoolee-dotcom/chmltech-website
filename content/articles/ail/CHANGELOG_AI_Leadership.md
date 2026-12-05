# AI Leadership series — changelog

## V4.2 — 2026-12-04 (site V5.113)
- Fixed three citations that printed as raw code in callouts: Part 9 had two (Gartner, Competition Bureau) and Part 10 had one (Competition Bureau). The build now fails if template code is left in a page.

## V4.1 — 2026-12-04 (site V5.112)
- Part 9: Table 5 shortened to fit the article column, with details moved to the caption. The vendor scorecard's name boxes moved above the table, so the table fits at every width, phones included.

## V4 — 2026-12-04 (site V5.111)
- Three optional extra parts: Part 9, choosing AI vendors and partners (with a vendor scorecard); Part 10, responsible AI and customer trust (with a customer-facing AI risk check); Part 11, from AI pilots to an AI operating system (with a stage figure and a maturity check). New sources were added to `ailcommon.py`. Each part can set its own `DATE` and `CHECKED`.
- The series is now 11 parts. Part 8 is relabelled as the last core part and links to Part 9. Part 1's intro is updated. The series box shows "eleven parts".
- Scorecard: governance now points to Parts 4 and 10, and data and tools to Parts 9 and 11; Parts 9–11 are added to the series list.
- Site-wide links (`ail_links.py`) and the AI menu now say eleven guides and list all 11 parts.
- Red-team report: `redteam/REDTEAM_PARTS_9-11_V4.md` (19 facts checked, 8 page findings, all addressed).

## Draft V3 — 2026-12-03 (not yet published)
Red-team fixes (reports in `redteam/REDTEAM_FACTS_V2.md`, 23 findings, and `redteam/REDTEAM_PAGES_V2.md`, 23 findings; all addressed).
- Facts: McKinsey 2026 sample described correctly (about a third of respondents at $1B+ firms, not weighted to them); KPMG 24%/34%
  now "Canadians surveyed"; Moffatt framed as liability for negligent misrepresentation, not a binding answer; AI for All described
  from the PMO release (12% to 60% adoption by 2034); Quebec s. 12.1 now cites LégisQuébec and includes timing and correction right;
  PIPEDA employee-data limit; WorkBC grant wording; BCG 10-20-70 as effort and investment; CEO-oversight caveat; survey dates.
- Coastline consistency: $30,000 is the pilot budget, training budgeted separately; order-entry saves 5 min per PO (21 h/month),
  payback 6.8 months; Part 8 notes about 19 months at day-90 numbers; one training schedule across Parts 3, 5 and 6 (87 staff hours);
  champions not double-counted; "operations manager" throughout; email-tool example at $400/month.
- Tools: Part 1 check links Parts 4, 5 and 7; Part 2 overlapping points wrap inside the chart, blank names ignored, darker Big-bet
  markers; Part 3 no "+$0", payback over 36 months shows "Over 3 years", stage-gate labels and description fixed; Part 4 policy adds
  health and payroll to red data; Part 5 states the weak-stage threshold; Part 6 helper gives one best fit and only recommends hiring
  for frequent, specialist work; Part 7 arrowheads touch the boxes and the swim lane stays readable on phones; Part 8 dashboard ignores
  unfilled measures, caps progress between 0 and 100%, handles a zero budget, states one decision rule everywhere, shows a scroll hint.
- Scorecard: "Find out first." wording, data area relabelled with a Part 3 link, PDF header strips tags, MIT caveat added.

## Draft V2 — 2026-12-03 (not yet published)
- Parts 1–3 expanded: Part 1 adds six signs of the IT-project trap, Canadian context (StatCan Q2 2026 adoption, AI for All strategy,
  no broad federal AI law), the five decisions by company size, questions for the IT provider, FAQ. Part 2 adds where projects start
  by industry, a two-hour workshop agenda, the reasons behind each Coastline score, FAQ. Part 3 adds how AI tools are priced,
  build/buy/partner, a realization-rate sensitivity table, FAQ.
- Parts 4–8 written: governance (traffic-light data figure, laws that apply, AI policy builder, register), people (productivity-dip
  figure, ADKAR readiness check, 90-day people plan), skills (roles, literacy session, upskill/hire/partner helper, training plan,
  B.C. Employer Training Grant), agents (five autonomy levels, autonomy picker, swim-lane figure, agent supervision), measurement
  (four layers, KPI card, 90-day review dashboard, portfolio, series summary).
- All eight parts linked (`PUBLISHED` in `ail/ailcommon.py`); scorecard priorities and its series list now link Parts 4–8.
- New sources: AI for All (PMO), Baker McKenzie, Osler (Ontario ESA), DataGuidance (Quebec s. 12.1), KPMG Canada and global trust studies,
  Gartner (agentic AI), WorkBC (ETG), McKinsey measurement framework.

## Draft V1 — 2026-12-03 (not yet published)
- Parts 1–3 drafted: `ai-is-a-leadership-decision-not-an-it-project` (five-decision check), `one-page-ai-strategy-for-smes`
  (interactive value vs feasibility matrix, one-page template), `budgeting-for-ai-real-cost-and-payback-for-smes`
  (cost and payback calculator with three presets, stage-gate figure). Worked example: Coastline Supply (fictional, Vancouver).
- Companion tool `ai-leadership-scorecard.html` (generator `content/gen/ai_leader_page.py`, script `assets/js/ai-leader.js`):
  24 questions in six areas, score by area, top priorities linked to the series, 90-day plan, emailed PDF (report_kind=aileader).
- Report worker: `aileader` kind added in `content/worker/chmltech-report-worker.js` (V30, tested locally 4 Dec 2026 with a real scorecard PDF; ready to deploy).
- Parts 4–8 show as "coming soon" (no links) in the series box and navigation (`PUBLISHED` in `ail/ailcommon.py`).
