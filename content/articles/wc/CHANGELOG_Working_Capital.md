# Working Capital for SMEs (Insights series): changelog

## V2 (2026-12-02): red team corrections, not published

Two independent red team reviews (finance and numbers; rendering and calculators). The arithmetic checked clean. These fixes were made.

**Finance and wording**
- Part 2: the 6-day "invoice raised after shipment" delay sat inside DSO, which runs from the invoice date. Replaced with "invoices sent late or to the wrong contact". Added a note that delays before invoicing show up in unbilled receivables or inventory.
- Part 2: the 30 days beyond terms are now described as late or mis-sent invoices, disputes and slow payers, not only "customers paying late".
- Part 1: "Revenue is recorded when you invoice" became "when the goods are delivered and invoiced".
- Part 4: Fraser Precision's credit purchases rose from $5.2M to $5.85M. Its purchases-based DPO is now 50 days, and 56 days at target, within net 60. The text now says the purchases-based figure must stay within agreed terms.
- Part 4: Pacific Harbour's supplier terms changed to net 30 to net 60, with net 60 agreed with three suppliers. DPO 45 was not reachable on net 45 terms.
- Part 4: supplier credit is now "no explicit interest, unless you give up an early-payment discount". The 37.2% is labelled a simple annual rate.
- Part 1: HST/GST became "GST/PST (HST in some provinces)". Added a note that sales tax in receivables and payables makes DSO and DPO read about 5–12% high.
- Part 1: rewrote the "Key idea". Working capital is a permanent investment with a yearly interest cost. The 70% figure is now "of the first year's extra gross profit".
- Part 1: "Series 3" became "liquidity series". Pacific Harbour's day values: 2 times for receivables, 2.3 times for inventory and payables. Cents per dollar now shown to one decimal (24.5).
- Part 3: "Insurance and property tax on stock" became "Insurance on stock" (Canada has no property tax on inventory).
- Part 3: the carrying cost saving is now flagged as an upper limit. Counting only funds and obsolescence (16%), it is $57k and $79k.
- Part 3: noted that the series uses year-end balances for both turnover and DIO.
- Parts 2 and 5: the monthly formula window now matches its multiplier (last 90 days × 90).
- Part 5: "Days removed" became "Days improved". The Table 1 caption now states it excludes the Part 4 discount. The 90-day plan weeks are now 7–12 and 13. "Programme" became "program". Takeaway shows $1,082k. Calculator label is now "Interest saved on all released cash".
- Part 2: "most SMEs" became "many SMEs".

**Pages and calculators**
- Display equations: each formula is now on its own line, and the long Part 5 formula is split across two lines. No equation overflows at 1280, 1000 or 390 px.
- Contrast: teal fills and text darkened to #0e7f78. Dark text on amber bars, dark amber for the Fraser label in Part 3 Figure 1. The hero series chip is darker.
- Part 1 Figure 2: gridlines drawn behind the bars, legend moved to a top row clear of the data.
- Part 3 Figure 1: legend moved off the gridline. Part 4 Figure 1: annotation moved off the 40% gridline. Part 2 Figure 2: the 1-day sliver label was removed and is now explained in the caption.
- Part 3 Table 3: the crushed "Main lever" column became a bullet list under the table.
- Tables: headers wrap; prose tables keep a minimum column width on phones. No overflow at 1280 or 1000 px.
- Mobile figures scroll sideways at a readable size, with a hint.
- Calculators:
  - Load with the manufacturer example selected (the Part 4 mixed default is fixed).
  - Part 4 resets output colours when net days are not longer than discount days.
  - Part 1 handles negative working capital.
  - Negative savings show in red.
  - Amounts under $500 are no longer shown as "$0k"; minus signs are consistent; "1 day" is singular.
  - Part 5 chart has a legend and a live aria-label.
- Accessibility: results use aria-live, tables use real captions with scope="col", and preset hover styles apply only on mouse devices.

## V1 (2026-12-01): first review drafts, not published

Five drafts, each a self-contained HTML page:

| Part | File | Planned URL |
|---|---|---|
| 1 | wc-01-operating-working-capital_V1.html | /post/operating-working-capital-for-smes |
| 2 | wc-02-receivable-days-dso_V1.html | /post/receivable-days-dso-for-smes |
| 3 | wc-03-inventory-days-and-turnover_V1.html | /post/inventory-days-and-turnover-for-smes |
| 4 | wc-04-payable-days-dpo_V1.html | /post/payable-days-dpo-for-smes |
| 5 | wc-05-cash-conversion-cycle_V1.html | /post/cash-conversion-cycle-for-smes |

**Worked example (used in every part):**
- Fraser Precision Fabricators: make-to-order steel fabricator in Vancouver, $10M revenue, 35% gross margin.
- Pacific Harbour Supply: industrial MRO distributor in Vancouver, $20M revenue, 25% gross margin.

All figures come from one shared model:
- 365-day year.
- DSO is measured on revenue; DIO and DPO are measured on cost of goods sold (COGS).
- 8% cost of funds and 25% inventory carrying cost are planning assumptions.

**What each part includes:**
- Series label "Working Capital series · Part N of 5".
- A series box at the top and a series list in the sidebar.
- A table of contents in the right sidebar.
- Links back to the previous part on the left and on to the next part on the right. Links between parts open at the top of the page.
- Equations written in LaTeX (rendered as MathML in the drafts).
- SVG figures, tables that fill the text column, and a slider calculator with buttons that load the manufacturer or distributor example.
- Links to the live inventory, OEE, quote-to-cash and layout posts.

**Checks run:**
- Every figure in the text is generated from the model.
- In each calculator, both example buttons were tested and the results match the article tables.
- No console errors.
- Table and figure numbers follow page order.
- No table overflows at 1280 px or 1000 px viewport width.

**To settle at publish:**
- New Insights category "Financial Management" (no finance category exists yet).
- Move the drafts into the site template and swap MathML for the site's equation renderer.
- Cover image family for the series.
- Replace local filenames with the final /post/ URLs.

## V5.100 (2026-12-02): related articles
- "Related articles" on each part now lists the other four parts in series order (was previous and next only).
