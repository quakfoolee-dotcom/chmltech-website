# Profitability for SMEs (Insights series): changelog

## V2 (2026-12-04): red team corrections, not published

Two independent red team reviews were run: one on finance and numbers, one on pages and calculators. The core P&L, break-even, operating leverage, discount and cash figures checked correct. These fixes were made.

**Finance and method**
- Part 2 margin bridge: V1 double-counted price.
  - The "volume" line included price revenue.
  - A 1% price rise was shown as 1 margin point.
  - Pacific Harbour's price line (+0.3 pts) contradicted its 2.5% price increase in Part 1.
- The bridge is now a price-volume-cost bridge:
  - Volume is real growth at last year's margin.
  - Price drops straight to gross profit.
  - Mix, cost and labour are the remainder.
  - Fraser Precision: volume +$185k, price +$99k, mix −$50k, steel −$112k, labour −$100k.
  - Pacific Harbour: volume +$258k, price +$488k, mix −$100k, supplier costs −$363k.
  - The text, figure, tables and calculator are rebuilt on this method. The calculator now takes both years' margins and the price increase.
- Part 5 job margins (25–45%) could not average to the company's 58% contribution margin. Jobs are now:
  - Beams: 45%, $360 per hour.
  - Enclosures: 64%, $800 per hour.
  - Stairs: 62%, $411 per hour.
  - Weighted margin is about 57%. The bottleneck is now the press brake alone.
- Break-even and losses are now labelled EBITDA level. A pre-tax break-even row was added:
  - Fraser Precision: $9.40M, 6.0% margin of safety. That equals last year's revenue.
  - Pacific Harbour: $16.75M, 16.3% margin of safety.
- Part 4 lenders: covenants are usually tested on reported EBITDA and cash flow. Lenders accept only documented one-offs and do not add back owner pay unless it actually falls. The title now reads "…What the Business Really Earns, and How Buyers and Lenders See It".
- Part 4 valuation: the multiple result is now labelled "illustrative enterprise value", before debt and working capital adjustments.
- Part 4 tax caveat on family payroll: payments to a family member who does not work in the business are often not tax-deductible and can lead to a reassessment.
- Part 4 owner pay:
  - Now "paid $400k in salary and bonus".
  - The market rate includes employer CPP/EI and benefits.
  - Owners paid by dividend need a downward adjustment.
- Part 4 wording: the working capital line is "this year's revenue increase"; "cash basis" was removed; the undefined "Series 3" reference was replaced; "programme" became "program".
- Part 2: added a note that this series keeps depreciation out of COGS for comparability.
- Part 1:
  - One definition of repeat revenue.
  - The customer-loss figures are labelled company-average and EBITDA level.
- Part 3:
  - Subtitle now says "40% or more than 70%".
  - The reversible-steps advice no longer calls overtime a fixed cost.
  - The table rows run fall / now / rise.
  - Doubled parentheses removed.
- Part 5:
  - "Most variable costs" do not fall with price (commissions do).
  - Product-line shares are shown to one decimal and add to 100.0%.

**Pages and calculators**
- Part 1 calculator showed "$NaNk" on load: a slider shared the id "top" with the page body. Renamed.
- Equations:
  - Operators now have proper spacing in the drafts.
  - Underbraces were replaced with separate equations.
- Mobile tables:
  - Captions stay visible.
  - Smaller type and padding.
  - A scroll hint.
  - Row labels are now row headers.
- Calculator edge cases:
  - Part 4 shows "n/a" for value when adjusted EBITDA ≤ 0.
  - Part 5 shows "Below break-even by $X".
  - Part 3 caps leverage display above 20×.
  - Part 4 margin now shows 2 decimals, matching the table (6.25%).
  - Part 1 contribution lost shown as $1.28M in both places.
  - Half-up rounding throughout, so the tables match the calculators (e.g. +$283k).
- Charts:
  - Darker amber for contrast.
  - Outlined markers in Part 3, and an EBITDA axis title.
  - "$0" axis labels.
- Accessibility:
  - Key-idea title colour darkened.
  - Main landmark added.
  - Scrollable tables and figures are keyboard-focusable regions.

**Checks after the fixes**
- No console errors and no NaN on load.
- Both calculator presets match the tables.
- No table or equation overflow at 1280 or 1000 px.

## V1 (2026-12-04): first review drafts, not published

Five drafts, each a self-contained HTML page:

| Part | File | Planned URL |
|---|---|---|
| 1 | pf-01-revenue-quality_V1.html | /post/revenue-quality-for-smes |
| 2 | pf-02-gross-margin-bridge_V1.html | /post/gross-margin-bridge-for-smes |
| 3 | pf-03-opex-and-operating-leverage_V1.html | /post/opex-and-operating-leverage-for-smes |
| 4 | pf-04-normalized-ebitda_V1.html | /post/normalized-ebitda-for-smes |
| 5 | pf-05-contribution-margin-and-break-even_V1.html | /post/contribution-margin-and-break-even-for-smes |

**Worked example:** the same two companies as the Working capital series.
- Fraser Precision Fabricators: $10M revenue, 35% gross margin.
- Pacific Harbour Supply: $20M revenue, 25% gross margin.

All figures come from one shared model:
- Full P&L to profit before tax.
- Fixed and variable cost split. Fraser Precision's direct labour is treated as fixed, and the text explains why.
- Prior year: $9.4M at 37.0% (Fraser) and $18.5M at 25.5% (Pacific).
- Margin bridges.
- Normalizing adjustments.
- Break-even and operating leverage.
- Cash bridge. Its working capital line uses the series' operating working capital ratios.

The 5× EBITDA multiple is labelled as an illustration, not a valuation.

**Key results:**

| Measure | Fraser Precision | Pacific Harbour |
|---|---|---|
| Real growth | 5.3% | 5.5% |
| Gross profit per employee | $88k | $200k |
| EBITDA reported → adjusted | $800k → $1,000k | $1,000k → $1,250k |
| Degree of operating leverage | 7.25× | 4.0× |
| Break-even revenue | $8.62M | $15.0M |
| Margin of safety | 13.8% | 25% |
| Extra volume to offset a 5% discount | 9.4% | 33% |
| Cash left after capex, working capital and interest | $153k | $403k |

Fraser Precision would make a loss of $476k if its largest customer left.

**Checks run:**
- In each calculator, both example buttons were tested and the results match the article tables.
- Table and figure numbering follows page order.
- No table or equation overflows at 1280 or 1000 px. Equations fit at 390 px.
- Figure labels moved clear of lines.

**To settle at publish:**
- Series name (draft: "Profitability series").
- Category: Financial Management, as for the Working capital series.
- Port to the site template using the same build as the Working capital series.
- A red team check before publishing.
