# Changelog: Choosing ERP and Business Software (free course)

## Version 2, Draft V6 (December 2026)
Red team fixes to the illustrations (no critical findings; 4 important, 11 minor, all applied):
- Lesson 14: price-list count corrected to 26 → 15 (12 kept plus 3 new restaurant tiers); figure, legend ("consolidated") and caption ("between 42% and 61%") match.
- Lesson 11: walk-away terms stated in the table (no cap or a cap above 5%; under 60 days' access or export only as a paid service); the negotiation figure now shows exactly the table's ranges, with better terms on the left in both bars.
- Contrast: white text kept only on dark fills; dark text on amber, light green, orange and mid-teal (heat-map score 4) so labels meet WCAG contrast.
- Phones and keyboards: every figure's scroll box is focusable with a label, and a "Scroll sideways to see the whole figure" hint shows on screens narrower than 820 px (assets/css/course.css).
- Smaller fixes: F and G shown as separate reasons in the funnel; recall labels no longer clip; heat-map caption explains that 5 means cheapest, legend swatches outlined; answer-scale caption says cost and risk rise as a rule of thumb; payback caption notes year-end points; cut-over chart has gridlines every 12 hours, milestone times labelled, and gridlines behind the bars.

## Version 2, Draft V5 (December 2026)
- Nine illustrations added, drawn as SVG in the course's own diagram style by the new content/courses/src/_illustrations.py, each with a caption:
  - Lesson 1: islands of data today against one system of record.
  - Lesson 4: cumulative net cash curve, base case and benefits 30% lower, with the payback point.
  - Lesson 6: funnel from the long list of eight to the shortlist of three, with the reasons systems dropped out.
  - Lesson 7: the five answer types (standard to not met) on a cost-and-risk scale.
  - Lesson 8: mock-recall times in the demonstrations against the 15-minute limit.
  - Lesson 9: the scorecard as a heat map.
  - Lesson 11: ask / can accept / walk-away ranges for the renewal cap and exit access, with the agreed points.
  - Lesson 14: records before cleansing and records migrated.
  - Lesson 15: the cut-over weekend as a Gantt chart.
- All figures fit the 760 px lesson column and scroll sideways inside their frame on phones.

## Version 2, Draft V4 (December 2026)
- Worked Cedar Ridge Foods examples added so each core lesson shows the deliverable, not only describes it:
  - Lesson 4 (7 to 12 min): six-step method for the business case; one-page case with six priced benefits ($168,344 a year), one-time cash release (about $600,000 from collecting in 42 days instead of 52, plus $160,000 of stock), a five-year cumulative table and the 30%-lower case (figures as revised by the red team fixes below).
  - Lesson 6 (7 to 10 min): long list of eight invented systems screened on five knock-out criteria to a shortlist of three.
  - Lesson 7 (7 to 11 min): the three finalists' answers to four requirements; System B's filled pricing template (partner fees, subscriptions, other yearly costs, hardware) and internal time.
  - Lesson 8 (8 to 10 min): the mock-recall demo scenario and how A, B and C scored.
  - Lesson 9 (7 to 11 min): how to run the scoring session; weights sensitivity table (agreed, cost-led, partner-led) showing B can lose to A.
  - Lesson 11 (7 to 11 min): ask / can accept / walk away / agreed table for eight contract terms.
  - Lesson 12 (7 to 9 min): core functions live at once, extras phased; five partner questions.
  - Lesson 13 (7 to 11 min): RACI table, key-user time, weekly agenda, three decision-log entries.
  - Lesson 14 (7 to 11 min): before/removed/migrated counts, field mapping, validation checks, three trial loads.
  - Lesson 15 (8 to 13 min): a six-step end-to-end test, go/no-go scorecard ("go, with conditions") and cut-over weekend plan.
  - Lesson 16 (7 to 9 min): results against the five goals three months after go-live.
  - Lesson 19: now a recap that points to each lesson's piece; goals extended to five; business case result added.
- New labs: "Does the winner survive a change of weights?" (calculator `erp_weights`, after lesson 9) and "Go-live readiness: ready, fix first or watch?" (ten items, after lesson 15). The course now has 7 labs.
- Four exam questions added (30 in total); answer positions reshuffled (seed 2201).
- Red team fixes (Draft V4, round 1):
  - Business case made realistic: internal time raised to about $90,000 (key users, controller, temporary clerk) and shown line by line; partner fees $150,000 for System B including project management and go-live support; scanners and label printers $18,000; a 10% contingency; year-1 benefits counted from go-live in month 6 (a quarter of a year); interest saved on the freed cash ($42,000 a year) added as a yearly benefit. Payback now about 39 months, $205,462 net over five years; the 30%-lower case does not pay back within five years.
  - Five-year costs updated everywhere: A $528,400, B $505,800, C $411,200 (lesson 19 text and figure); lesson 6 knock-out now about $610,000; lesson 11 fixed price $75,000; renewal clause clarified.
  - Lesson 9 now holds Cedar Ridge's full A/B/C scorecard (replacing the separate generic example) with one worked calculation, the scoring-session example, and a note that testing weights does not change the agreed ones.
  - Story consistency: lesson 6 on when weights are agreed; B's EDI certified with one chain, the second under way (lessons 6, 7, 15); lot L2411 is chili paste used in sauce batch B-0917; first-expiry picking; 31 of 34 users trained; cut-over window defined; about 60 open orders at cut-over; suppliers owned by the accounts lead; emailed orders still typed until AI drafts switch on; goals listed consistently in lessons 3, 4 and 19; core functions live together in month 6 after signing.
  - Terms explained: loaded cost, carrying cost, statement of work, API, accruals. Lesson 1 and 16 references to Cedar Ridge updated.
  - Labs: weights calculator label and note ("try moving 5 points"), comment linking its scores to the source; go-live lab has two less obvious "Ready" items. Exam question on weights shortened so the answer no longer stands out.

## Version 2, Draft V3 (December 2026)
- Lesson 3 expanded (8 to 14 minutes): a seven-step method for mapping a process, and a quote-to-cash case study at Cedar Ridge Foods (the fictional company of lesson 19) with a current-state swim lane marking six numbered pain points, a table of what was measured, a future-state swim lane, and a table turning each pain point into a requirement. Diagrams are drawn by the new content/courses/src/_diagrams.py; full-size PNGs are in assets/media/courses/. The knowledge check's wrong answers were lengthened to match.

## Version 2 (Draft, December 2026)

### Added
- Module 5, "AI, Automation and Integration", with four lessons (17–20):
  - 17. AI features in business software: what to believe (assistants, agents, AI inside features; six-point demo test; AI pricing; keep AI in proportion)
  - 18. Automation and integration patterns (four approaches from built-in features to custom API; system of record; errors, limits, integration register; outside AI agents and MCP; review time)
  - 19. Worked example: Cedar Ridge Foods, a fictional food distributor taken through the whole method (goals, must-haves, AI scenario, scorecard 3.80 / 3.90 / 3.55, five-year costs $405,400 / $382,800 / $303,200, final round, contract, phased plan)
  - 20. Running AI safely after go-live (risk-based rule set, access and logs, usage budget, Canadian privacy, quarterly review)
- Lab "Judging AI claims in a demonstration" (classify, nine items, after lesson 17).
- Lab "Automation payback with review time" (new calculator `ai_automation_payback` in assets/js/course.js, after lesson 18; defaults give 8.3 months payback, with 48 working weeks a year).
- Figures: "Ways to automate or connect" (lesson 18), "Cedar Ridge Foods: five-year total cost" (lesson 19), "The quarterly AI review" (lesson 20).
- Six exam questions (now 26; pass mark unchanged at 70%).
- Answer keys: knowledge-check and exam answers now sit at shuffled positions (seed 2201) instead of a fixed A–B–C–D cycle, and wrong answers in the V1 questions were rewritten to similar lengths so the correct one no longer stands out; the build now runs the length check.
- A "Read more" link to a related Insights article in every lesson.

### Changed
- Lesson 1: mentions Module 5.
- Lesson 2: new section on the AI and automation layer.
- Lesson 4: Funding page linked.
- Lesson 5: "AI and automation" requirement type; integration row adds system of record; AI scenario example.
- Lesson 7: RFP pricing template asks about AI.
- Lesson 8: "Script the AI features too".
- Lesson 9: AI scored inside existing criteria.
- Lesson 10: AI and automation cost row; example now includes $4,000 a year for AI, so TCO is $300,000 ($200 per user per month); AI pricing questions. TCO lab gains an "AI add-ons and usage per year" input; figure updated.
- Lesson 11: contract terms on AI and your data.
- Lesson 14: clean data and AI.
- Lesson 15: testing integrations and automated flows.
- Lesson 16: AI and automation in phase two; checklist item on AI and integrations.
- Course tagline, summary and outcomes.

### Unchanged
- Progress saved in browsers is kept: the new lessons are numbered 17–20, so earlier progress shows as 16 of 20. Learners who already passed keep their certificate and exam access; others must complete the four new lessons before the exam unlocks.

### Red team fixes (Draft V2, round 1)
- Vendor neutrality: Business Central links cut from 12 to 4 (lessons 6, 8, 17, 18), each labelled "Worked example, one product (Microsoft Dynamics 365 Business Central)"; lesson 2 states that Chmltech is not a reseller or partner of any vendor and that such examples are not recommendations. Other links replaced with vendor-neutral articles.
- Lesson 20 privacy: rewritten so provincial laws (BC, Alberta, Quebec) and PIPEDA are described by where each applies; added BC security duty, Alberta notice and named country, Quebec assessment for transfers to other provinces or countries, and Bill C-36 status (second reading, December 2026). PIPEDA spelled out.
- Lesson 19: Systems A, B and C stated as invented; full cost breakdowns for all three ($405,400 / $382,800 / $303,200); contract names where AI processing happens; lesson range and criterion name corrected; EDI wording clarified.
- Redirected links in lessons 12 and 13 replaced; lesson 3 link labels match current article titles.
- Lesson 18: API and low-code explained; MCP described as an open standard; API limits include concurrent requests; table and figure now point the same way.
- Lesson 10: usage credits explained; billing units can change. TCO lab intro and note updated.
- Payback calculator: "Working weeks per year" input, default 48.
- Lesson 5 takeaway and lesson 11 practice task updated; exam questions on review time and connecting systems reworded; one AI-claims lab item replaced so "your" no longer marks the "Count it" answers.
