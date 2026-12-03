# Red-team fact check: Canada SME outlook series (Parts 1 to 6)
Checked 3 December 2026 against the sources cited, using web search and fetch. These links could not be fetched because the permission requests went unanswered: budget.canada.ca/2026 Annex 1, parl.ca LEGISinfo C-43, canada.ca fin_tariff release, ISED KSS (verified through node/439 instead), and the BoC MPR projections page (verified on a second attempt). Where I verified a claim through another source, that source is named.

## Findings

1. **Part 2 (also the Part 4 heatmap and the Part 2 calculator).** Quoted: "CUSMA does nothing against the sector tariffs under Section 232 or the list-based tariffs under Section 338" and the calculator code `b=Math.min(val('s232')/100,1-a)`.
   - **Problem:** The series treats Section 338 and Section 232 as separate pools. Since 15 September 2026, Section 338 duties stack on top of Section 232 duties "where applicable". Proclamation 11076 (23 Oct, effective 30 Oct) says the 50% applies "in addition to section 232 duties". Before that date, Section 232 goods were exempt from Section 338. The article and the calculator both describe the pre-15 September rules, so the calculator understates duty for any product covered by both.
   - **Evidence:** https://www.tradecommissioner.gc.ca/en/market-industry-info/search-country-region/country/canada-united-states-export/us-tariffs/answers-common-questions-tariffs.html (modified 2026-11-02); https://www.presidency.ucsb.edu/node/396938
   - **Severity:** Critical.
   - **Fix:** Add a sentence and a row to the table saying Section 338 now stacks on Section 232 where applicable. In the calculator, let the two shares overlap (add an "on both lists" share), or remove the `min()` and add a note.

2. **Part 2 (and the Part 4 heatmap rows for Dairy and Alcoholic beverages).** The tariff layers table and the "Section 338: not just dairy, alcohol and cars" section.
   - **Problem:** The series leaves out that since 29 September 2026 the US has banned imports, under Section 338, of motorcycles, alcoholic beverages, dairy ingredients and whey products, molasses and sugar-processing products, and non-alcoholic beer. For those exporters the issue is now a ban, not a 50% tariff. The heatmap note "A named Section 338 target" understates this.
   - **Evidence:** TCS FAQ (above).
   - **Severity:** Critical.
   - **Fix:** Add an "Import bans (since 29 Sept)" row to T_REGIMES, an event to the timeline, and a clause in the Dairy and Alcohol heatmap notes.

3. **Part 2.** Quoted: "From 8 September, Canadian counter-tariffs of 15%, 25% or 50% apply to about C$27.6 billion of US-origin goods … The list was trimmed to 629 tariff items shortly after", plus the stat tile "C$27.6B, Goods covered, and matched by Canada" and the timeline label "counter-tariffs on C$27.6B".
   - **Problem:** Gowling (the cited source) says the revision cut the list from 874 to 629 items by removing all fish and seafood, that Finance said the tariffs "continue to target approximately $20 billion", and that the $27.6B figure was not updated. The stat tile also sits next to "50% Section 338 tariff", which suggests the US Section 338 list is worth C$27.6B. DWT puts the US list at about $20B.
   - **Evidence:** https://gowlingwlg.com/en/insights-resources/articles/2026/ottawa-calibrated-retaliatory-tariffs; https://taxnews.ey.com/news/2026-1859-canada-announces-counter-tariffs-in-response-to-new-us-tariffs
   - **Severity:** Major.
   - **Fix:** Use "about $20 billion (C$27.6B as first announced)". Relabel the tile as "Canadian counter-tariffs, about $20B of US goods".

4. **Part 1 (fiscal table, Figure 4, text and data.py FISCAL).** Quoted: "Quebec … −$8.6B … Budget, 18 March; fall update pending" and "Quebec's March budget projected $8.6 billion".
   - **Problem:** These are not "the latest update published by that government". Quebec's pre-election report (August 2026) cut the 2026–27 deficit to $7.7B, $0.9B lower than in March. The cited qc_dj source says exactly this. The registry title "Quebec's 2026 Economic Update … (27 November 2026)" is also misleading: the Desjardins piece is a preview of the update, which had not yet been released.
   - **Evidence:** https://www.desjardins.com/en/savings-investment/economic-studies/quebec-budget-november-27-2026.html
   - **Severity:** Major.
   - **Fix:** Use −$7.7B (pre-election report, Aug 2026; March budget −$8.6B), and check the legal basis versus the figure before Generations Fund deposits. Rename the qc_dj title to "preview of the fall update".

5. **Part 3 (Mega Deduction section and "What to do now").**
   - **Problem:** Two material terms are missing. (a) Under the draft legislation, individuals and partnerships with individual members cannot use the deduction to create or increase a loss, which matters for unincorporated SMEs. (b) Eligible property is property acquired on or after 15 September 2026, so purchases already made may qualify once the measure is enacted. Without these, "Unused amounts help later" can mislead sole proprietors.
   - **Evidence:** https://www.millerthomson.com/en/?p=56022
   - **Severity:** Major. This edges into tax advice.
   - **Fix:** Add both points to the Mega Deduction section with "proposed; confirm with your accountant".

6. **Part 2 (stat tile and T_REGIMES).** Quoted: "More than 550 listed lines" and "covering roughly US$20 billion".
   - **Problem:** DWT gives 554 eight-digit lines at launch (22 August) and "approximately $20 billion" with no currency stated. The scope changed on 15 September (added cheeses, paper, structural steel components; removed cement, salt and others) and again on 30 October, so 554 is out of date. "US$" is not in the source.
   - **Evidence:** https://www.dwt.com/insights/2026/08/section-338-tariffs-canadian-goods; TCS FAQ
   - **Severity:** Minor.
   - **Fix:** Use "about 550 lines at launch (August), amended on 15 Sept and 30 Oct" and "about $20 billion a year".

7. **Part 2.** Quoted: "chemicals, plastics, prepared food, metal items, textiles and more" (cited to dwt_338).
   - **Problem:** DWT lists alcohol, hockey equipment, maple syrup, plywood and dairy. Plastics, furniture, electronics and apparel come from TCS and PwC. Chemicals and "metal items" are not supported. Metals were excluded until the 15 September stacking change.
   - **Evidence:** DWT; TCS FAQ; https://www.pwc.com/ca/en/services/tax/publications/tax-insights/us-imposes-tariffs-dairy-alcohol-vehicles-2026.html
   - **Severity:** Minor.
   - **Fix:** Use the TCS and PwC categories and cite them.

8. **Part 2 (calculator).** The Section 338 share is charged 50% only.
   - **Problem:** PwC says the 50% is "added to existing tariffs". A non-CUSMA good on a Section 338 list would also pay the 10% Section 301 tariff.
   - **Evidence:** PwC (above).
   - **Severity:** Minor.
   - **Fix:** Add a note, or apply `+nc*0.10` to the Section 338 share.

9. **Part 2.** Quoted: "extended its general remission … for one year, to 30 June 2028, and widened it to more goods used in manufacturing, mining, quarrying and oil and gas extraction".
   - **Problem:** The widening was to non-steel goods used in mining, quarrying and oil and gas extraction, plus all goods used by public education entities. Manufacturing or processing was already a covered end use. "For one year" could not be checked because the canada.ca link could not be fetched. The phase-out dates match: 1 Dec 2026 (certain trailers) and 1 Feb 2027 (aluminum wire and extrusions, paperboard).
   - **Evidence:** https://www.ghy.com/trade-compliance/canada-us-tariff-relief-june-2028/
   - **Severity:** Minor.
   - **Fix:** Reword the widening. Confirm the prior expiry date before saying "one year".

10. **Part 1.** Quoted: "excluding both food and energy it was 1.8%" (cited to sc_cpi).
    - **Problem:** The CPI Daily text gives the excluding-energy figure (2.0%) but not an excluding-food-and-energy figure. 1.8% may be in a table, but it could not be confirmed.
    - **Evidence:** https://www150.statcan.gc.ca/n1/daily-quotidien/261116/dq261116a-eng.htm
    - **Severity:** Minor.
    - **Fix:** Check Table 18-10-0004 or drop the figure.

11. **Part 1 / Part 6 (forecast figures).** IMF 1.1/1.7, PBO 0.9/1.5, OECD 2027 at 1.3%, and the Finance scenarios 1.0/1.7/2.0.
    - **Problem:** The Budget Annex 1 page could not be fetched. Confirmed elsewhere: survey 1.0/1.7 and CPI 2.2 (Scotiabank) and OECD 2026 at 0.9 (headline). The spring update (SEU) supply-disruption scenario also had 2027 at 1.0%, so check that the Budget scenarios were not copied from the SEU.
    - **Evidence:** https://www.scotiabank.com/content/dam/scotiabank/sub-brands/scotiabank-economics/english/documents/fiscal-pulse/2026fedbudget.pdf; https://budget.canada.ca/update-miseajour/2026/report-rapport/anx1-en.html
    - **Severity:** Minor, unverified.
    - **Fix:** Re-verify Budget Table A1.1 and the scenario table directly.

12. **Part 1.** Quoted: "Alberta … +$2.0B (August update)".
    - **Problem:** Desjardins reports a $6.4B improvement from Q1 to $8.5B, which implies about $2.1B at Q1.
    - **Evidence:** https://www.desjardins.com/en/savings-investment/economic-studies/alberta-budget-update-26-november-2026.html
    - **Severity:** Minor.
    - **Fix:** Check the Q1 document and use its exact figure.

13. **Part 1.** Quoted: "Earlier, preliminary estimates had shown the population shrinking" and "From 2022 to 2024 Canada added more than a million people a year".
    - **Problem:** Neither sentence has a citation. The cited September release does not say what earlier estimates showed. Calendar-year 2024 growth was well under 1 million.
    - **Evidence:** https://www150.statcan.gc.ca/n1/daily-quotidien/260923/dq260923a-eng.htm
    - **Severity:** Minor.
    - **Fix:** Cite the earlier quarterly release, and say "in the years to July 2023 and July 2024".

14. **Part 5.** The BDC "30% of SMEs using AI in 2025" figure appears next to StatCan's 12.2% (2025).
    - **Problem:** The two figures conflict on the surface (different definitions and populations) and the text does not explain it, so readers may see a contradiction.
    - **Evidence:** https://www.bdc.ca/en/about/mediaroom/news-releases/bdc-launches-lift-getting-canadian-smes-off-the-ai-sidelines; https://www150.statcan.gc.ca/n1/daily-quotidien/260527/dq260527a-eng.htm
    - **Severity:** Minor.
    - **Fix:** Add "BDC counts any AI use by SMEs; StatCan counts AI used to produce goods or services by all businesses".

15. **Part 5.** Quoted: "The study also used survey waves from before today's generative AI tools."
    - **Problem:** Not confirmed. The Daily summary does not give the survey years.
    - **Evidence:** https://www150.statcan.gc.ca/n1/daily-quotidien/260422/dq260422a-eng.pdf
    - **Severity:** Minor.
    - **Fix:** Cite the reference years from the full paper, or delete the sentence.

16. **Part 6.** Quoted: "That adds about 5 cents a litre on gasoline in February and 10 cents from April."
    - **Problem:** This is correct for gasoline. For an SME audience, diesel is only 2¢ and then 4¢ a litre, and the text does not say so.
    - **Evidence:** https://www.canada.ca/en/department-finance/news/2026/10/legislation-passes-to-extend-the-federal-fuel-excise-tax-relief-for-canadians.html
    - **Severity:** Minor.
    - **Fix:** Add "(diesel: 2¢, then 4¢)".

17. **Part 1 (naming).** "Fall Economic Statement, 29 October" (Ontario).
    - **Problem:** The official title is the "2026 Fall Economic Outlook and Fiscal Review". The figures are correct: −$16.9B, from −$13.8B in the spring budget.
    - **Evidence:** https://www.mnp.ca/en/insights/directory/highlights-from-ontarios-2026-fall-economic-outlook
    - **Severity:** Minor.
    - **Fix:** Use the official name.

18. **Part 3.** The Canada Growth Incentive is cited to cgi (Castanet).
    - **Problem:** The Castanet page could not be fetched, and the matching CP article on advisor.ca does not mention the incentive. The $15M exemption itself is confirmed by Scotiabank, DLA Piper and Investment Executive.
    - **Evidence:** https://www.dlapiper.com/en/insights/publications/2026/11/canada-budget-2026-the-canada-growth-incentive
    - **Severity:** Minor.
    - **Fix:** Replace the citation.

19. **Calculators, Parts 1 and 6.**
    - **Problem:** Both add extra interest to "operating profit / margin", which by definition is before interest.
    - **Severity:** Minor.
    - **Fix:** Relabel as "profit after interest change" or "pre-tax profit".

20. **Calculator, Part 3.** The CCA loop stops at 60 years.
    - **Problem:** For a 4% class, about 8.6% of the cost is still undeducted at the cutoff, so the expensing gain is slightly overstated at low rates.
    - **Severity:** Minor.
    - **Fix:** Add the PV of the remaining UCC as a perpetuity: `ucc*r*t/(d+r)/(1+d)^60`.

21. **Part 4.** Quoted: "a weak dollar helps inbound travel".
    - **Problem:** No source or data given.
    - **Severity:** Minor.
    - **Fix:** Cite, or delete.

22. **data.py.**
    - **Problem:** `CEBA_OUTSTANDING = 7.21 (Public Accounts)` has no SOURCES key and is not used in the text. The cited CEBA page gives $8.1B outstanding as of Nov 2024.
    - **Severity:** Minor, housekeeping.
    - **Fix:** Remove it, or add a source.

**No arithmetic errors found in the charts.** Chart labels match data.py. The timeline day offsets are correct (the Part 2 axis month ticks are one day late, which is negligible). Exporter segments 65.9 / 19.8 / 14.3 sum to 100. The CCA claim "about half by year 4" is right (53.9%). The quarter point on $1M is $2,500. The Part 1 calculator distributor preset gives a −$22k net (needs 3.18% against 2.9% passed through), as the text says. The Part 5 calculator preset gives a net of $0, as the text says.

**Advice and overconfidence:** Generally well caveated: "proposed, not yet law", "do not buy for the deduction", "threat, not current rate", and the sources box. No threat is stated as enacted. The 50% vehicle tariff is correctly labelled as threatened: TCS (Nov 2) and Proclamation 11076 contain no 1 Jan 2027 vehicle or steel rate.

## Verified as correct
- GDP annualized −1.5, 1.3, −0.6, 0.9, 4.1, 2.2; Q3 +0.5% q/q; September −0.3%; government non-residential structures +7.9%; household spending +0.5%; saving rate 3.0%; machinery and equipment down; Q3 beat consensus (1.5%) (StatCan Table 3 and Daily, Global News).
- BoC raised to 2.5% on 28 Oct (from 2.25%), first hike in three years, "could be a need to increase further … proceed carefully"; GDP 1.0 / 2.0; CPI 2027 3.1% average, 2.6% Q4/Q4; business investment about 4% and residential investment under 1% in 2027–28; next decision 9 Dec; 2027 dates 27 Jan (MPR) and 3 Mar.
- CPI 3.1% (same as Sept), excluding energy 2.0%, gasoline +30.9% (base effect from Oct 2025), food from stores 2.0%.
- LFS: unemployment 6.7% (second straight rise), employment −4,700, wages +2.2% ($37.89), self-employment +52,000 y/y.
- Population 41,798,407, +189,425 (+0.5%), lowest growth rate since 1915/16; NPR −154,614; peak 2.8% in 2023/24.
- Federal deficit −$62.3B against −$65.3B in the SEU (about $3B lower); $142.1B in new measures; Mega Deduction $36.1B; private-sector survey 1.0 / 1.7 and CPI 2.2; PR 380k and temporary residents 370k.
- Ontario −$16.9B (from −$13.8B); Ontario matches the Mega Deduction. BC −$13.8B (+$450M from −$13.3B). Alberta +$8.5B from −$9.4B.
- CFIB: 12-month index 57.3 (+6.4), 3-month 45.9, price plans 2.9%, hiring 12% against layoffs 14%, 565 responses, 3–9 Nov.
- ISED: 1.10M employer businesses (SMEs 1,096,141).
- Section 232 metals: since 6 Apr, 15–50% of full value, 10% if at least 85% US metal, exempt under 15% metal; autos 25% on non-US content, CUSMA parts currently excluded; lumber 10%; furniture 25%→30% and cabinets/vanities 25%→50% on 1 Jan 2027. Section 301 10% since 24 Jul, CUSMA goods exempt. Section 338 50% from 22 Aug, three proclamations, CUSMA goods not exempt (White House, PwC, DWT).
- Canadian counter-tariffs from 8 Sep at 15/25/50%, "dollar for dollar, rate for rate"; trimmed to 629 items. Remission to 30 Jun 2028 (announced 9 Nov); some relief ends 1 Dec 2026.
- Exporters: 85.7% sell to the US, 65.9% only to the US (highest since 2003). China suspension extended to end-2028 for canola meal, peas, lobster and crab; canola oil still at 100%; steel/aluminum waivers extended. Philippines FTA concluded and ACAFTA substantially concluded on 14 Nov; ASEAN almost 700M people; both aimed at signature in 2027.
- Mega Deduction: announced 15 Sep, permanent, more than 65% of investment, Classes 1 and 3 excluded, M&P buildings keep the Budget 2025 expensing. Bill C-43 (Budget 2026 Implementation Act, No. 1) first reading 26 Nov. Defence Industrial Strategy: 70%, $180B, $290B over 10 years, BDC Defence Platform, SME revenues +$5.1B a year. Fuel excise (Bill C-38, royal assent 29 Oct): suspended since 20 Apr, to 31 Jan 2027; half rate 1 Feb–31 Mar; full from 1 Apr.
- LNG Canada Phase 2: $33B, FID 29 Sep, capacity doubled to 28 Mtpa, early 2030s. Bell Sherwood/Regina: 300 MW, more than 500 workers, more than 30 local firms, first data hall in H1 2027.
- Jobs dependent on US demand: 1.9M people, 9.3% of employment (2024).
- Insolvencies: 1,133 in Q3 (−11.6% q/q, +2.3% y/y); accommodation and food services 16.4%, construction 14.9%; 12-month −5.6%.
- CEBA: 5% term loans due 31 Dec 2026; unpaid loans go to collection and are assigned to the CRA.
- StatCan AI: 19.2% / 12.2% / 6.1%; data analytics and text analytics are the top uses; industries 42.3 / 40.4 / 32.4 / 9.2 / 7.9 / 4.5; plans 25.2% (14.5% a year earlier), no plans 52.7%, 79.1% of those say not relevant; cost obstacles 59.8% against 64.3%. AI productivity study: 16.8%, largely explained by which firms adopt.
- BDC LIFT: 24 Apr 2026, $500M, loans $25k–$5M, includes advisory support; BDC's figures: 30% of SMEs used AI in 2025, 24% more productive.
- OECD Economic Outlook on 4 Dec 2026.
