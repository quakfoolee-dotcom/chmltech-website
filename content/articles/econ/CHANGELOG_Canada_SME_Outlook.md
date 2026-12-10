# Canada SME outlook series — changelog

## Site V5.146 — 2026-12-10 (Parts 1 and 6)
- Data note reworded to one sentence: "Data as of 9 December 2026 for the Bank of Canada rate and 3 December 2026 for all other figures." Byline shows "Updated Dec 9, 2026"; publish date stays 3 December.

## Site V5.143 — 2026-12-09 (Parts 1 and 6)
- Bank of Canada raised its rate to 2.75% on 9 December 2026 (from 2.50%). Part 1: rate tile, prices-and-rates section, rate-hikes callout, key points, description. Part 6: interest-rate section and timeline label. Next decision 27 January 2027. Data note marks the rate update date.

Six Insights articles (category Economy & Outlook) built from the 18 November 2026 report "Canada's split-screen economy"
and its 3 December 2026 revised edition, with the revised edition's corrections applied and figures re-checked against
primary sources as of 3 December 2026.

## Part 1 Draft V1 — 2026-12-03 (not published)
- `post/canadian-economy-2026-what-it-means-for-smes`: growth, forecasts, population, prices and rates, jobs and wages,
  government balances, CFIB sentiment, five practical steps.
- Four SVG figures (quarterly GDP, forecast dot chart, CPI measures vs target, 2026–27 budget balances), one table,
  key-number strip, cost-squeeze calculator (energy, interest, other cost inflation vs price increase; three presets).
- Corrections folded in from the revised edition: GDP sequence from the 30 Nov release (Q2 4.1%, Q3 2.2%, Q1 0.9%,
  Q4 2025 −0.6%); Alberta's $8.5B surplus (26 Nov update) replaces the spring deficit; CFIB November replaces October;
  forecasts shown with their dates, not as one consensus; SME count labelled as December 2024 employer enterprises.
- Also updated on re-check: B.C. 2026–27 deficit $13.8B (First Quarterly Report, 14 Sep), not the $13.3B budget figure.
- New category `economy-outlook` ("Economy & Outlook"): `add_article.py` CAT_NAMES, Insights filter (Strategy & Growth
  group), cover family "economy" with a new split-path motif (`covers.py` `m_split`), exam hub mapping to Business and Finance.
- To check before publishing: the Bank of Canada decision on 9 December 2026 and the November Labour Force Survey (4 December).

## Part 6 Draft V1 — 2026-12-03 (not published)
- `post/canada-sme-outlook-2027`: forecasts and composition (business vs residential investment), four forces (trade,
  energy and fuel excise, interest rates, Mega Deduction), three scenarios table, scenario stress-test calculator
  (three presets), dates-to-watch timeline (to scale, Dec 2026–Apr 2027), year-end checks (CEBA, landed costs,
  capital timing), 90-day plan table, governance, monthly tracking, takeaways.
- Corrections folded in: forecasts kept with their own inflation assumptions; Mega Deduction shown as proposed in
  Bill C-43 (not law); tariff relief product- and use-specific with the 9 Nov extension to 30 June 2028; CEBA default
  described as collections, not automatic insolvency; defence and project pipelines treated as conditional, not revenue.
- New sources verified: Finance Canada tariff relief (9 Nov), fuel excise restoration (Bill C-38: half rate 1 Feb, full
  1 Apr 2027), US 50% tariff threat for 1 Jan 2027, CEBA due 31 Dec 2026, BDC LIFT ($500M, $25k–$5M loans).

## Parts 2–5 Draft V1 — 2026-12-03 (not published)
- Part 2 `post/us-tariffs-2026-what-canadian-smes-need-to-know`: tariff layers table, vertical 2026 timeline, exporter chart, China table, US tariff cost calculator.
- Part 3 `post/budget-2026-what-it-means-for-canadian-smes`: measures table, Mega Deduction explained, write-off chart, expensing calculator, who gains table.
- Part 4 `post/canadian-sectors-2026-who-gains-and-who-is-squeezed`: interactive 19-sector heatmap (filter, sort), 2027 opportunities table, indirect channels.
- Part 5 `post/canadian-smes-in-2026-financing-ceba-and-ai-adoption`: confidence, insolvencies, CEBA, financing table, AI adoption charts, AI pilot payback calculator. The universal "chasm" classification of the source report is dropped.
- Insights finder: series added to the Strategy & Growth shelf row; new priority "Plan for 2027: economy, tariffs and budget".

## Draft V2 — 2026-12-03 (red team fixes, not published)
Two independent red team reviews (facts and sources; pages and calculators), reports in `redteam/`.
- Facts: Section 338 stacking on Section 232 since 15 Sept and US import bans since 29 Sept added (Part 2 table, text, timeline; Part 4 dairy, alcohol and machinery notes); counter-tariff value now about $20B after the list was trimmed (C$27.6B as first announced); Quebec 2026–27 deficit −$7.7B (pre-election report) replaces the March −$8.6B; Mega Deduction acquisition date (15 Sept 2026) and the loss restriction for individuals and partnerships added; Section 338 line count dated "at launch"; remission widening reworded; CPI excluding food and energy, population and Canada Growth Incentive citations replaced; BDC vs StatCan AI definitions explained; diesel excise amounts added; Ontario statement renamed; unsupported "weak dollar" note removed.
- Calculators: Part 2 takes separate shares for Section 338 only, Section 232 only and both (stacked), scaled if over 100%, with Section 301 on the non-CUSMA share; Parts 1 and 6 relabelled as profit before tax; Part 3 adds the present value of the undeducted pool after 60 years; Part 5 shows a zero result in neutral colour.
- Pages: Part 1 fiscal chart label, Part 2 exporter legend, Part 6 timeline spacing, heatmap contrast, sort order and aria state, minus signs, Insights card order.
- Still to confirm before publishing: Budget 2026 Annex 1 figures (IMF, PBO, Finance 2027 scenarios) could not be fetched directly; the Bank of Canada decision on 9 December.
