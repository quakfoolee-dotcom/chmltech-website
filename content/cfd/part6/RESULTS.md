# CFD series Part 6: where every number comes from

Article source: `content/articles/cfd_part6_article.py` → `content/articles/buy-outsource-or-build-what-cfd-costs-a-small-company.json`.
Model: `content/cfd/part6/model.py` → `results.json`. Calculator: `assets/js/cfd6.js` (same `calc`; `check_js.py`: 2,000 random cases varying every input and override, fixed/var/total all compared, 0 mismatches).
No solver runs in this part (cost model only).

## Model results quoted (US dollars, three years, undiscounted)
| Quantity | Value | From |
|---|---|---|
| One typical study a year: buy / cloud / outsource / build / tests | $111K / $53K / $38K / $67K / $90K | results.json presets.plant |
| Twelve typical a year | $342K / $274K / $454K / $411K / $1.08M | presets.maker |
| Two complex a year | $195K / $138K / $154K / $192K / $450K | presets.twophase |
| Break-even vs outsourcing, typical (cloud, buy, build) | 2, 6, 6 studies a year | breakeven_by_cx.typical |
| Simple | 7, 20, 26 | breakeven_by_cx.simple |
| Complex | 2, 4, not within 60 | breakeven_by_cx.complex |
| Two typical a year: cloud / outsource | $73K / $76K | results.json n2_typical |
| Cloud break-even (typical) at subscription $5K / $10K / $20K / $30K | 2 / 2 / 4 / 6 a year | cloud_sub_sensitivity |
| Compute cost of a typical study | 1,000 core-h × $0.10 = $100 | CX.typical.core × coreHr |

## Researched prices (checked November 2026; URLs in the article's Sources list)
| Figure | Source |
|---|---|
| Ansys: smaller Ansys package (any product) US$10K–50K (Ozen, Mar 2024), not a yearly rate; perpetual Ansys **Mechanical** (structural) ~US$22K + 18–20%/yr (WorQuick, Jan 2025); no published Fluent/CFX price; Ansys part of Synopsys since July 2025 | thepricer.org/ansys-cost, updated Nov 21, 2026 |
| STAR-CCM+ Power Session: fixed yearly/multi-year, unlimited cores, quote only | resolved-analytics (Siemens reseller) |
| COMSOL: quote only; maintenance 20–25% of purchase | humusoft.cz (COMSOL reseller) |
| SolidWorks Flow Simulation US$2,435–8,118 (3-month or 1-year term) | hawkridgesys.com store |
| Autodesk CFD 2027 is current (no successor); CFD Ultimate 2027 annual subscription US$8,738.99 at a US reseller | help.autodesk.com What's New 2027; cdw.com product 9115998 |
| SimScale Community free, 2,000 core-h, 10 sims; paid quote only; Professional 10,000 core-h | simscale.com/product/pricing |
| Cloud compute ~US$0.10/core-h on demand, ~$0.03 spot | cfd.direct/cloud/aws/pricing |
| OpenFOAM training GBP 1,250 / EUR 1,450 per course; two for GBP 2,300 | cfd.direct/openfoam-training/europe |
| Consultants US$1,500–4,500/analysis or US$80–120/h; ~US$2,000 simple 2D to ~US$20,000 complex (US, 2022–23; no current Canadian source found) | cadcrowd.com (published Oct 12, 2022, updated Feb 10, 2023) |
| SimScale article (2026): European Gravitational Observatory paid tens of thousands of euros in consultancy fees on each cleanroom airflow project (case undated; FEA quote no longer used) | simscale.com blog, updated Sep 21, 2026 |
| SR&ED: Bill C-15 Royal Assent Mar 26, 2026; CA$6M limit for 35% refundable credit; capital eligible again; tax years from Dec 16, 2024 | taxnews.ey.com, Mar 30, 2026 |
| Budget 2026 (Nov 5, 2026) proposals, not law: regulatory/certification tests and validations; IP registration and maintenance costs for SR&ED-developed IP; tests, technological validations and studies for initial regulatory approval or certification necessary to commercialize (tax years from Nov 5, 2026) | pwc.com 2026 federal budget analysis |
| SR&ED extras: phase-out CA$15M–75M taxable capital; eligible Canadian public corporations | taxnews.ey.com |
| NRC IRAP: incorporated for-profit, up to 500 FTE, technology development, not guaranteed | nrc.canada.ca |

## Assumptions (labelled as such in the article; all editable in Figure 2)
Licence $25,000/yr (assumption; no CFD vendor publishes a yearly price), cloud subscription $10,000/yr (assumption; quote only; the only published cloud CFD subscription found was simulationHub at $5,000/yr in 2019, too old to use), cloud learning 40 h, workstation $6,000, vendor course $3,000 + 80 h,
OpenFOAM course $1,700 (≈ EUR 1,450) + 300 h learning + 80 h template setup, first-year factors 1.5 / 1.3 / 2.0, open-source steady factor 1.3,
review 8 h per bought study, staff $75/h; per-study hours 24/80/200, core-hours 50/1,000/10,000, consultant $3K/$12K/$25K (scaled from the 2022–23 US$2K–20K figures; $25K is above that range),
physical test $10K/$30K/$75K (assumption, no source).

## Known weaknesses
- Commercial licence and cloud subscription prices are not published; the model's figures are assumptions inside (licence) or without (cloud) a sourced range. The cloud route's early break-even (2 a year) depends mostly on the $10K subscription assumption.
- Consultant ranges come from a 2022–23 US blog, dated plainly in the article; no current or Canadian rate source was found.
- Physical test costs and in-house hours are unsourced assumptions.
- Model is undiscounted, excludes the value of faster answers, and treats learning as a year-1 multiplier.
