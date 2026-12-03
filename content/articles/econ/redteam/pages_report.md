# Red-team QA: Canada SME outlook series (6 pages), branch v5.105-canada-sme-outlook

Reviewed 3 December 2026. Pages were loaded as file:// in Chromium (Playwright) at 1440, 900 and 390 px. Scripts: /home/claude/redteam/layout.py (layout and SVG collision checks), figs.py (element screenshots), calc.py (calculators), hm.py (heatmap), ins*.py (insights filter). Raw results: layout.json, calc.json. Full-page screenshots: p{1..6}_{1440,900,390}.png. Element screenshots: fig_p*_*.png, calc_p*.png, stats_p*.png, toc_p*.png, insights_econ_chip.png.

## What passed (no action needed)
- Console and page errors: none on any page at any width. No failed requests.
- Horizontal page overflow: none at 1440, 900 or 390 (scrollWidth equals the viewport). Wide tables and figures scroll inside their own containers, as in the working capital series.
- Key-number strip, sidebar table of contents, series box: no clipping at any width.
- Calculators (Parts 1, 2, 3, 5, 6): every slider updates its readout and the outputs. Every preset sets all of its values (checked against the preset objects in econ1–6.js). The highlighted preset clears when a slider moves. No NaN, Infinity or undefined at any slider minimum or maximum, or with every slider at its minimum or maximum. Hand calculations match the first preset on every calculator:
  - P1 Distributor: energy 8M×3%×25% = $60k; interest 1.2M×1% = $12k; other 7.28M×2.5% = $182k; price increase needed 254k/8M = 3.2%; net 232k−254k = −$22k; margin 458k/8.232M = 5.6%. All match.
  - P2 Machinery parts: duty 5M×(0.2×50% + 0.3×25% + 0.5×10%×10%) = $900k (18.0%); absorbed 40% = $360k; margin 28% − 7.2 = 20.8%. All match.
  - P3 Machinery: year 1 with expensing 500k×11% = $55k; standard CCA 50k×11% = $5.5k (shows $6k); present-value gain $11,994 (shows $12k, 2.4%). All match.
  - P5 Quoting: 60×75 = $4.5k; net 4,500×75% − 1,500 = $1,875 (+$2k); payback 20,000/1,875 = 10.7 months; first year +$2.5k (+$3k). All match.
  - P6 Fabricator: base 6M×32% − 1.5M = $420k; +2% gives $458k; +8% gives $574k; −10% less 10k interest gives $218k; break-even −21.9%. All match.
- Part 4 heatmap: the filters show the right rows (all 19; favourable 6; mixed 2; adverse 11; matches data-net). Each column heading sorts ascending on the first click and descending on the second, for all four columns. Filtering still works after sorting.
- Links: every internal link resolves to a file in the repo (extensionless links resolve to .html), including ../funding#match (id="match" exists in funding.html), ../digital-assessment, ../cyber-readiness-assessment, ../book and the exam hub. The ../insights#cat=… links are hash routes that insights-filter.js handles.
- Citations: on all six pages the #src-N anchors exist, are numbered 1..N in order of first use, and every source is cited at least once.
- Series box: correct current-part marker on every page. Prev/next: Part 1 has next only, Parts 2–5 have both, Part 6 has prev only, and all targets are correct. Related articles list the other five parts on every page.
- insights.html: all six cards are present. Strategy & Growth > Economy & Outlook can be selected and shows exactly 6, with the counter showing 6. The "Canada SME outlook 6" series facet works. sitemap.xml has all six URLs. JSON-LD parses, canonical URLs are correct and the og:image files exist.
- Accessibility: every chart SVG has role="img" and an aria-label. Presets, filters and sort controls are real `<button type="button">` elements. Every slider has a `<label for>` and an `<output for>`. The calculator output panel has aria-live="polite".
- Text: no raw @@CITE, {D., {{ or double-escaped entities in the output. A pass for words found nowhere else on the site turned up no typos.

## Findings

1. **Part 1, all viewports: Figure 4 label "+$8.5B surplus" is clipped at the right edge of the SVG.** Severity: **major**.
   Evidence: fig_p1_3_1440.png shows only "+$8.5B"; the word "surplus" falls outside viewBox 0 0 760 300. Snippet: `<text x="712.4" y="236.0" ... text-anchor="start">+$8.5B surplus</text>` (p1.py line 102). The x-axis is too narrow for a start-anchored label at x≈712.
   Fix: in p1.py either shorten the label to "+$8.5B" (the axis already shows the sign), or widen the right margin or shrink the positive axis range so that x + label width is under 750. Another option is to put the label inside the bar or to the left of the zero line.

2. **Part 2, all viewports: Figure 2 segment labels "US and other markets" and "Other markets only" overlap.** Severity: **major**.
   Evidence: fig_p2_1_1440.png ("US and other marketsOther markets only" runs together under the blue and teal segments). The collision check flags TEXT OVERLAP at 1440, 900 and 390.
   Fix: in p2.py (lines 56–57) put the labels of narrow segments on two lines (for example "US and" / "other markets"), stagger them vertically, or move the labels to a legend under the bar. Another option is to right-align the last label to the bar end.

3. **Part 6, all viewports: Figure 2 timeline, the dashed leader of "1 Apr" runs into its own label, and the 31 Dec and 1 Jan markers overlap.** Severity: **minor**.
   Evidence: fig_p6_1_1440.png. The "1 Apr Fuel excise back at full rate" label sits directly under the dot, and the dashed stem (#e9a23b) crosses the label box. The red 31 Dec dot is half hidden behind the 1 Jan dot.
   Fix: in p6.py give the below-axis labels a longer stem (or offset the 1 Apr label right of its stem, like the others), and offset one of the 31 Dec / 1 Jan dots vertically or draw them as a pair.

4. **Part 2, calculator: Section 338 and Section 232 shares can add up to more than 100%, and the excess is silently dropped.** Severity: **major** (the screen shows inputs that the result ignores).
   Evidence: econ2.js `b=Math.min(val('s232')/100,1-a)`. In calc.json, with s338 = 100% the Section 232 slider can move from 0 to 100% with no change in any output. The readout still shows e.g. "80%" next to "Share under Section 232".
   Fix: limit s232 to (100 − s338) when s338 changes, by setting its max attribute and value; or show a note such as "Section 232 share capped at 20% (shares cannot exceed 100%)"; or define the second slider as a "share of the remainder".

5. **Part 4 heatmap: white text on the "High −" (adverse) cells fails WCAG AA contrast.** Severity: **minor/major (accessibility)**.
   Evidence (hm.py): white #fff on #c8553d = 4.35:1, at 13.5 px bold, which is under 18.66 px and so counts as normal text. Needs 4.5:1. The same pair is used for the "adverse" legend chip. The other cells pass: Med − 7.1, Med ± 7.8, Med + 6.9, High ± 6.6, High + 4.85, Low/n/a 5.1.
   Fix: darken the adverse fill slightly, e.g. #b8452f (about 5.1:1 with white), in econ.css and p4.py.

6. **Part 4 heatmap: sorting puts "Low", "n/a", "Med ±" and "High ±" in the same place.** Severity: **minor** (logic).
   Evidence: in data-v, Low = 0, n/a = 0, Med ± = 0 and High ± = 0, so sorting "Other geopolitics" places Agri-food (High ±, high exposure) among the Low-exposure rows. The table header says it sorts "by that channel", which suggests sorting by exposure, but the sort is by signed effect.
   Fix: sort by (sign, then magnitude) with a secondary key, e.g. ± = 0 but High± ahead of Med± ahead of Low ahead of n/a. Or reword the hint to "sort from most adverse to most favourable".

7. **Part 4 heatmap: filter and sort state is not exposed to assistive technology.** Severity: **minor**.
   Evidence: the filter buttons have no aria-pressed, and the `<th>` elements have no aria-sort (hm.py output: aria-pressed None, aria-sort None). The only cue is the class "on" and a CSS "↕" glyph that does not show the direction.
   Fix: in econ4.js set aria-pressed on the filter buttons and aria-sort="ascending|descending" on the active `<th>`. Show ▲/▼ instead of ↕.

8. **Part 4 at 390 px: the heatmap scrolls sideways with only the sector column and about 1.5 channel columns visible, and the Overall column is off-screen.** Severity: **minor**.
   Evidence: crop_p4hm_390.png. tbody th is 38% wide, and the table has min-width 620px.
   Fix: under 600 px, make the sector `<th>` sticky (position:sticky; left:0) and hide the .hm-sub descriptions or reduce the sector column to about 30%. Or move the Overall column next to the sector name.

9. **Part 5, calculator default preset: "Net monthly benefit +$0" is shown in red, and small amounts are rounded to whole $k.** Severity: **minor**.
   Evidence: calc_p5_1440.png and calc.json. Invoice preset: 100×40×50% − 2,000 = 0 gives "+$0" with the bad class. Customer-service preset: net $860 shows as "+$1k", and first year $2,320 shows as "+$2k".
   Fix: show "$0 (break-even)" in a neutral colour when net = 0. In econ.js fmt.money, show whole dollars below $10k (e.g. "$860", "$2,320") so that small pilots are not rounded away.

10. **Part 1 Figure 1 and Part 6 calculator: negative numbers use ASCII "-" while the rest of the series uses "−" (U+2212).** Severity: **minor**.
    Evidence: Figure 1 labels "-1.5%", "-0.6%" and axis "-1%", "-2%" (fig_p1_0_1440.png), against "−$62.3B" in Figure 4. The Part 6 slider readout "Revenue change, weak growth -10%" comes from sliderOut using toLocaleString.
    Fix: in p1.py format negatives with "−". In econ.js sliderOut, replace a leading "-" with "−" (as fmt.neg does).

11. **SVG axis labels render at 8.7 px at 390 px** (Parts 1, 3, 5 and 6; e.g. "0%", "$125k", "10%"). Severity: **minor**.
    Evidence: layout.json "TINY 8.7px" at 390 for every chart with 11.5px axis text. The svg min-width of 600px scales the 760 viewBox by 0.79.
    Fix: raise axis tick font-size from 11.5 to 12.5–13 in ecommon.py, or raise the mobile min-width to 680px. The working capital series has the same convention, so this is optional.

12. **Part 1, Figure 2: the "1.1" value label (IMF row) sits on the 1.0% gridline, and other value and axis labels touch light gridlines** (Figure 1 "-1.5%"/"-0.6%", Figure 3 "1.8%" over the dashed 2% target line, Part 3 "71%"). Severity: **minor (cosmetic)**.
    Evidence: layout.json "TEXT x line:#e8edf3". The gridline is very light, so it is barely visible in fig_p1_1_1440.png and fig_p1_2_1440.png. Figure 3's "1.8%" label crosses the red dashed target line.
    Fix: optional. Add a white paint-order stroke (`paint-order:stroke; stroke:#fff; stroke-width:3px`) to value labels in ecommon.py.

13. **Part 1 Figure 2 caption and legend use colour names only ("2026 (navy) and 2027 (teal)").** Severity: **minor (accessibility)**.
    Evidence: fig_p1_1_1440.png caption. A legend is present, so the meaning is still available.
    Fix: optional. Say "2026 (left dot) and 2027 (right dot)", or use a different marker shape for 2027.

14. **insights.html: the six series cards appear in the order 1, 6, 2, 3, 4, 5 under the Economy & Outlook filter.** Severity: **minor**.
    Evidence: insights_econ_chip.png (Part 6 is second). All six share the date 2026-12-03, so the tie-break is not by part number.
    Fix: stagger the publish times or dates, or add a part-number tie-break in add_article.py / insights ordering, so that Part 1→6 reads in order.

15. **insights.html: the lead says "222 articles" but the page holds 221 article cards.** Severity: **minor (pre-existing)**.
    Evidence: main had "216 articles" with 215 cards; the branch has "222" with 221. The off-by-one comes from main, and the +6 delta is consistent.
    Fix: check how the count in the lead is computed in content/gen. Not caused by this series.

16. **Related, older posts are not tied into the new category.** Severity: **minor (suggestion)**.
    Evidence: post/canada-budget-2026-what-manufacturers-and-process-plants-should-know.html and post/tariffs-and-how-they-affect-economies-a-2025-perspective.html cover the same topics but are not tagged economy-outlook or linked from Parts 2 and 3.
    Fix: consider adding economy-outlook to their categories and a "see also" link from Part 3 (budget) and Part 2 (tariffs).

17. **Part 4 content check: Transportation and logistics is rated "Med +" on Domestic policy while its note says "the fuel excise returns in 2027".** Severity: **minor (editorial)**.
    Evidence: heatmap row in p4.py; the note reads as an adverse domestic-policy effect.
    Fix: confirm the rating (Med − or Med ± may fit better), or add the favourable domestic driver to the note.

Note (not a defect): the footer of every page contains `<!-- TODO: replace with Chmltech profile URLs -->`. It is site-wide and not part of this series.
