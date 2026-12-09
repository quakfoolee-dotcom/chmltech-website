"""Shared helpers for the Canada SME outlook series (V5.105): slugs, sources and numbered citations,
series box and navigation, tables, figures, callouts, KPI strip, calculator markup and SVG helpers.

Sources: content/articles/econ/p1.py ... p6.py (one per part), data.py (every published figure with its source key).
Build:   python3 content/articles/econ_articles.py
"""
import html, re

SER_NAME = "Canada SME outlook series"
OF = 6
SLUGS = {1: "canadian-economy-2026-what-it-means-for-smes", 2: "us-tariffs-2026-what-canadian-smes-need-to-know",
         3: "budget-2026-what-it-means-for-canadian-smes", 4: "canadian-sectors-2026-who-gains-and-who-is-squeezed",
         5: "canadian-smes-in-2026-financing-ceba-and-ai-adoption", 6: "canada-sme-outlook-2027"}
PARTS = [(1, "The 2026 economy: growth, inflation and rates"), (2, "Tariffs and trade: what CUSMA still protects"),
         (3, "Budget 2026: the capital push and the Mega Deduction"), (4, "Sectors: who gains and who is squeezed"),
         (5, "SMEs in 2026: financing, CEBA and AI adoption"), (6, "Outlook 2027: scenarios and a 90-day plan")]
SERIES = dict(PARTS)

# ---------- sources: key -> (title, url). Cited with cite("key"); numbered in order of first use per article ----------
SOURCES = {
    "sc_gdp_q3": ("Statistics Canada, The Daily: Gross domestic product, income and expenditure, third quarter 2026 (30 November 2026)",
                  "https://www150.statcan.gc.ca/n1/daily-quotidien/261130/dq261130a-eng.htm"),
    "sc_gdp_t3": ("Statistics Canada: Real GDP, annualized quarterly growth, Table 3 of the 30 November 2026 release",
                  "https://www150.statcan.gc.ca/n1/daily-quotidien/261130/t003a-eng.htm"),
    "boc_rate": ("Bank of Canada: Bank of Canada raises the policy rate by 25 basis points to 2½% (28 October 2026)",
                 "https://www.bankofcanada.ca/2026/10/fad-press-release-2026-10-28/"),
    "boc_proj": ("Bank of Canada: Monetary Policy Report, October 2026, projections",
                 "https://www.bankofcanada.ca/publications/mpr/mpr-2026-10-28/projections/"),
    "boc_outlook": ("Bank of Canada: Monetary Policy Report, October 2026, Canadian outlook",
                    "https://www.bankofcanada.ca/publications/mpr/mpr-2026-10-28/canadian-outlook/"),
    "fin_anx1": ("Finance Canada: Budget 2026, Annex 1, economic and fiscal projections (5 November 2026)",
                 "https://www.budget.canada.ca/2026/report-rapport/anx1-en.html"),
    "oecd_sep": ("OECD: Economic Outlook, Interim Report, September 2026",
                 "https://www.oecd.org/en/publications/2026/09/oecd-economic-outlook-interim-report-september-2026_8312492f/full-report.html"),
    "sc_cpi": ("Statistics Canada, The Daily: Consumer Price Index, October 2026 (16 November 2026)",
               "https://www150.statcan.gc.ca/n1/daily-quotidien/261116/dq261116a-eng.htm"),
    "sc_lfs": ("Statistics Canada, The Daily: Labour Force Survey, October 2026 (6 November 2026)",
               "https://www150.statcan.gc.ca/n1/daily-quotidien/261106/dq261106a-eng.htm"),
    "sc_pop": ("Statistics Canada, The Daily: Canada's population estimates, July 1, 2026 (23 September 2026)",
               "https://www150.statcan.gc.ca/n1/daily-quotidien/260923/dq260923a-eng.htm"),
    "cfib_nov": ("CFIB: Monthly Business Barometer, November 2026 (565 responses, 3–9 November)",
                 "https://www.cfib-fcei.ca/en/research-economic-analysis/business-barometer"),
    "ab_q2": ("Government of Alberta: Budget 2026 and the 2026–27 second-quarter fiscal update (26 November 2026)",
              "https://www.alberta.ca/budget"),
    "on_fes": ("TD Economics: 2026 Ontario Fall Fiscal Update, wider deficits amid targeted stimulus (29 October 2026)",
               "https://economics.td.com/domains/economics.td.com/documents/reports/rs/OntarioEconomicStatement2026.pdf"),
    "bc_q1": ("Government of British Columbia: First Quarterly Report 2026/27 news release (14 September 2026)",
              "https://news.gov.bc.ca/releases/2026FIN0031-001066"),
    "qc_rbc": ("RBC Economics: Quebec Budget 2026–27 (March 2026)", "https://www.rbc.com/en/economics/?p=8405"),
    "qc_td": ("TD Economics: 2026 Quebec Budget, fiscal restraint anchors path back to balance (18 March 2026)",
              "https://economics.td.com/quebec-budget"),
    "qc_dj": ("Desjardins Economic Studies: Quebec's 2026 Economic Update, from promises to choices (preview of the fall update, 27 November 2026)",
              "https://www.desjardins.com/en/savings-investment/economic-studies/quebec-budget-november-27-2026.html"),
    "ised_kss": ("ISED: Key Small Business Statistics 2025 (December 2024 enterprise counts)",
                 "https://ised-isde.canada.ca/site/sme-research-statistics/en/key-small-business-statistics/key-small-business-statistics-2025"),
    "fin_tariff": ("Finance Canada: Canada modifies tariff relief measures to better support workers and businesses (9 November 2026)",
                   "https://www.canada.ca/en/department-finance/news/2026/11/canada-modifies-tariff-relief-measures-to-better-support-workers-and-businesses.html"),
    "us_jan27": ("S&P Global: Trump vows tariff retaliation in escalating trade dispute with Canada (24 August 2026)",
                 "https://www.spglobal.com/market-intelligence/en/news-insights/articles/2026/8/trump-vows-tariff-retaliation-in-escalating-trade-dispute-with-canada-105334123"),
    "fin_c43": ("Finance Canada: Minister Champagne introduces legislation to implement Budget 2026 (26 November 2026)",
                "https://www.canada.ca/en/department-finance/news/2026/11/minister-champagne-introduces-legislation-to-implement-budget-2026-masters-of-our-destiny.html"),
    "parl_c43": ("Parliament of Canada, LEGISinfo: Bill C-43 (45th Parliament, 1st session)", "https://www.parl.ca/legisinfo/en/bill/45-1/c-43"),
    "ceba": ("Finance Canada: Canada Emergency Business Account, loan repayment and collections",
             "https://www.canada.ca/en/department-finance/corporate/transparency/2024/ceba-cuec/part-8.html"),
    "fuel": ("Finance Canada: Legislation passes to extend the federal fuel excise tax relief for Canadians (29 October 2026)",
             "https://www.canada.ca/en/department-finance/news/2026/10/legislation-passes-to-extend-the-federal-fuel-excise-tax-relief-for-canadians.html"),
    "boc_dec": ("Bank of Canada: Bank of Canada raises the policy rate by 25 basis points to 2¾% (9 December 2026)",
                "https://www.bankofcanada.ca/2026/12/fad-press-release-2026-12-09/"),
    "boc_dec_os": ("Bank of Canada: Monetary Policy Decision Press Conference Opening Statement (9 December 2026)",
                   "https://www.bankofcanada.ca/2026/12/opening-statement-2026-12-09/"),
    "boc_2027": ("Bank of Canada: 2027 schedule for policy interest rate announcements and other major publications",
                 "https://www.bankofcanada.ca/2026/07/bank-canada-publishes-2027-schedule-policy-interest-rate-announcements-other-major-publications/"),
    "bdc_lift": ("BDC: BDC launches LIFT, getting Canadian SMEs off the AI sidelines (24 April 2026)",
                 "https://www.bdc.ca/en/about/mediaroom/news-releases/bdc-launches-lift-getting-canadian-smes-off-the-ai-sidelines"),
    "opc_ai": ("Office of the Privacy Commissioner of Canada: Principles for responsible, trustworthy and privacy-protective generative AI",
               "https://www.priv.gc.ca/en/privacy-topics/technology/artificial-intelligence/gd_principles_ai/"),
    "pwc_338": ("PwC Canada Tax Insights: US imposes 50% tariffs on Canadian dairy, alcoholic beverages, motor vehicles and various other goods (updated 25 August 2026)",
                "https://www.pwc.com/ca/en/services/tax/publications/tax-insights/us-imposes-tariffs-dairy-alcohol-vehicles-2026.html"),
    "wh_338": ("The White House: Fact sheet, President Trump imposes additional tariffs on Canada (July 2026)",
               "https://www.whitehouse.gov/fact-sheets/2026/07/fact-sheet-president-donald-j-trump-imposes-additional-tariffs-on-canada/"),
    "dwt_338": ("Davis Wright Tremaine: Fifty percent Section 338 tariffs on many Canadian goods effective August 22 (August 2026)",
                "https://www.dwt.com/insights/2026/08/section-338-tariffs-canadian-goods"),
    "tcs_faq": ("Trade Commissioner Service: Answers to common questions about U.S. tariffs",
                "https://www.tradecommissioner.gc.ca/en/market-industry-info/search-country-region/country/canada-united-states-export/us-tariffs/answers-common-questions-tariffs.html"),
    "pwc_232": ("PwC Canada Tax Insights: US tariffs on steel, aluminum and copper imports from Canada (June 2026 update)",
                "https://www.pwc.com/ca/en/services/tax/publications/tax-insights/us-tariffs-steel-aluminum-copper-imports-update-2026.html"),
    "lv_wood": ("Livingston International: Section 232 duties delayed on upholstered furniture, kitchen cabinets and vanities",
                "https://www.livingstonintl.com/section-232-duties-delayed-on-upholstered-furniture-kitchen-cabinets-and-vanities-2/"),
    "ey_counter": ("EY Tax News: Canada announces counter-tariffs in response to new US tariffs (28 August 2026)",
                   "https://taxnews.ey.com/news/2026-1859-canada-announces-counter-tariffs-in-response-to-new-us-tariffs"),
    "gowling": ("Gowling WLG: Ottawa announces calibrated retaliatory tariffs (August 2026)",
                "https://gowlingwlg.com/en/insights-resources/articles/2026/ottawa-calibrated-retaliatory-tariffs"),
    "sc_exporters": ("Statistics Canada: Trade in goods by exporter characteristics, 2024", "https://www.statcan.gc.ca/o1/en/app/8086-trade-goods-exporter-characteristics-2024"),
    "china_ext": ("Farm Progress: Canada, China extend tariff deal, aim to boost Canadian exports (November 2026)",
                  "https://www.farmprogress.com/marketing/canada-china-extend-tariff-deal-aim-to-boost-canadian-exports"),
    "china_oil": ("BNN Bloomberg: Tariff-free extension with China brings Canadian producers certainty in an uncertain time (6 November 2026)",
                  "https://www.bnnbloomberg.ca/tariffs/2026/11/06/tariff-free-extension-with-china-brings-canadian-producers-certainty-in-an-uncertain-time/"),
    "pm_asean": ("Prime Minister of Canada: Canada concludes negotiations on two new free trade agreements (14 November 2026)",
                 "https://www.pm.gc.ca/en/node/54549"),
    "bc_tariff": ("Government of British Columbia: US tariffs fact sheet (Section 232, 301 and 338)",
                  "https://www2.gov.bc.ca/assets/gov/employment-business-and-economic-development/tariffs/11082_tariff_factsheet.pdf"),
    "cp24_budget": ("CP24 / The Canadian Press: Carney government adds $142B in new spending to spur economic growth, address affordability (5 November 2026)",
                    "https://www.cp24.com/news/canada/2026/11/05/carney-government-adds-142b-in-new-spending-to-spur-economic-growth-address-affordability/"),
    "osler_mega": ("Osler: Canadian prime minister announces Productivity Mega Deduction (15 September 2026)", "https://www.osler.com/?p=126808"),
    "mt_mega": ("Miller Thomson: The Productivity Mega Deduction, what qualifies and what does not", "https://www.millerthomson.com/en/?p=56022"),
    "fin_mega": ("Parliamentary Secretary highlights the Productivity Mega Deduction in Budget 2026 (Government of Canada release, November 2026)",
                 "https://www.cantechletter.com/newswires/parliamentary-secretary-to-the-leader-of-the-government-in-the-house-of-commons-highlights-the-productivity-mega-deduction-in-budget-2026/"),
    "cgi": ("Castanet / The Canadian Press: Budget 2026, Liberals pin tax changes, billions in spending on economic sovereignty (6 November 2026)",
            "https://www.castanet.net/news/Canada/636915/Budget-2026-Liberals-pin-tax-changes-billions-in-spending-on-economic-sovereignty-"),
    "on_mega": ("MNP: Highlights from Ontario's 2026 Fall Economic Outlook (29 October 2026)",
                "https://www.mnp.ca/en/insights/directory/highlights-from-ontarios-2026-fall-economic-outlook"),
    "pm_dis": ("Prime Minister of Canada: Prime Minister Carney launches Canada's first Defence Industrial Strategy (17 February 2026)",
               "https://www.pm.gc.ca/en/news/news-releases/2026/02/17/prime-minister-carney-launches-canadas-first-defence-industrial"),
    "gow_dis": ("Gowling WLG: Canada's Defence Industrial Strategy (February 2026)", "https://gowlingwlg.com/en/insights-resources/articles/2026/canada-defence-industrial-strategy"),
    "ctv_imm": ("CTV News: Canada's new immigration plan revealed in federal budget (November 2026)",
                "https://www.ctvnews.ca/politics/article/canadas-new-immigration-plan-revealed-in-federal-budget/"),
    "sc_usdep": ("Statistics Canada, Insights on Canadian Society: Employment in industries dependent on U.S. demand for Canadian exports (October 2025)",
                 "https://www150.statcan.gc.ca/n1/pub/75-006-x/2025003/article/00004-eng.htm"),
    "pm_lng": ("Prime Minister of Canada: Prime Minister Carney welcomes LNG Canada Phase 2 (29 September 2026)",
               "https://www.pm.gc.ca/en/news/news-releases/2026/09/29/prime-minister-carney-welcomes-lng-canada-phase-2-second-largest"),
    "ot_lng": ("Offshore Technology: Shell advances LNG Canada phase two project with FID (29 September 2026)",
               "https://www.offshore-technology.com/newsletters/shell-lng-canada-phase-2-project-fid/"),
    "sk_bell": ("Government of Saskatchewan: Bell AI Fabric provides construction update in Saskatchewan (1 October 2026)",
                "https://www.saskatchewan.ca/government/news-and-media/2026/october/01/bell-ai-fabric"),
    "iic_bell": ("iPhone in Canada: Bell's Saskatchewan AI data centre takes shape ahead of 2027 opening (1 October 2026)",
                 "https://www.iphoneincanada.ca/2026/10/01/bell-saskatchewan-ai-data-centre-2027-opening/"),
    "sc_ai_q2": ("Statistics Canada: Analysis on artificial intelligence use by businesses in Canada, second quarter of 2026 (11 June 2026)",
                 "https://www150.statcan.gc.ca/n1/pub/11-621-m/11-621-m2026010-eng.htm"),
    "sc_cbs_q2": ("Statistics Canada, The Daily: Canadian Survey on Business Conditions, second quarter 2026 (27 May 2026)",
                  "https://www150.statcan.gc.ca/n1/daily-quotidien/260527/dq260527a-eng.htm"),
    "sc_cbs_q3": ("Statistics Canada, The Daily: Canadian Survey on Business Conditions, third quarter 2026 (31 August 2026)",
                  "https://www150.statcan.gc.ca/n1/daily-quotidien/260831/dq260831a-eng.htm"),
    "sc_ai_prod": ("Statistics Canada, Economic and Social Reports: Artificial intelligence adoption and productivity in Canadian firms (22 April 2026)",
                   "https://www150.statcan.gc.ca/n1/pub/36-28-0001/2026004/article/00002-eng.htm"),
    "sc_ai_prod_d": ("Statistics Canada, The Daily: Economic and Social Reports, April 2026 (22 April 2026)",
                     "https://www150.statcan.gc.ca/n1/daily-quotidien/260422/dq260422a-eng.pdf"),
    "insolv": ("Global News: Canada recorded 36K consumer insolvencies for third straight quarter (November 2026; OSB data)",
               "https://globalnews.ca/news/12152676/canada-consumer-insolvencies-q3-2026/"),
    "insolv12": ("Retail Insider: Canadian consumer insolvencies remain above 36,000 for a third straight quarter, CAIRP (November 2026)",
                 "https://retail-insider.com/?p=212190"),
    "cov_338": ("Covington: Section 338 tariffs on Canada take effect as Canada announces retaliatory response (August 2026)",
                "https://www.cov.com/en/news-and-insights/insights/2026/08/section-338-tariffs-on-canada-take-effect-as-canada-announces-retaliatory-response"),
    "ghy_rem": ("GHY International: Canada extends US tariff relief for businesses to June 2028; now includes non-steel goods (9 November 2026)",
                "https://www.ghy.com/trade-compliance/canada-us-tariff-relief-june-2028/"),
    "adv_cpi": ("Advisor.ca / The Canadian Press: Inflation unchanged at 3.1% in October (16 November 2026)",
                "https://www.advisor.ca/economy/economic-indicators/inflation-unchanged-at-3-1-in-october/"),
    "hca_pop": ("HR Reporter (HCAmag): Canada's population growth just hit an 80-year low (September 2026)",
                "https://www.hcamag.com/ca/news/general/canadas-population-growth-just-hit-an-80-year-low/590940"),
    "dla_cgi": ("DLA Piper: Canada Budget 2026, the Canada Growth Incentive (November 2026)",
                "https://www.dlapiper.com/en/insights/publications/2026/11/canada-budget-2026-the-canada-growth-incentive"),
}


def cite(*keys):
    for k in keys: assert k in SOURCES, k
    return "".join(f"@@CITE:{k}@@" for k in keys)


def finalize(body):
    """Number the citations in order of first use (adjacent citations are joined as [1][2]). Returns (body, ordered keys)."""
    order = []

    def rep(mo):
        k = mo.group(1)
        if k not in order: order.append(k)
        n = order.index(k) + 1
        return f'<sup class="cite"><a href="#src-{n}" aria-label="Source {n}">[{n}]</a></sup>'
    body = re.sub(r"@@CITE:(\w+)@@", rep, body)
    return body, order


def sources_html(order, checked="3 December 2026"):
    li = "".join(f'<li id="src-{i}"><a href="{SOURCES[k][1]}" rel="noopener" target="_blank">{SOURCES[k][0]}</a></li>'
                 for i, k in enumerate(order, 1))
    return (f'<h2 id="sources">Sources and data dates</h2>\n'
            f'<aside class="asof"><p><b>Data as of {checked}.</b> Official statistics are estimates and are revised. '
            'Forecasts carry the date and assumptions of the institution that made them, and provincial figures come from '
            'updates released at different times, so each is labelled with its date. Dollar amounts are Canadian. '
            'Nothing here is legal, tax or investment advice.</p></aside>\n'
            f'<ol class="ec-src">{li}</ol>')


def plink(part, text=None):
    return f'<a href="{SLUGS[part]}.html">{text or "Part&nbsp;" + str(part)}</a>'


def series_box(part):
    items = "".join(f'<li class="{"cur" if p == part else ""}">' + (f'{t} <em>(this article)</em>' if p == part else plink(p, t)) + "</li>"
                    for p, t in PARTS)
    return f'<div class="ec-series"><p>{SER_NAME}: six parts</p><ol>{items}</ol></div>'


def series_nav(part):
    prev = f'<a href="{SLUGS[part-1]}.html">← Part&nbsp;{part-1}: {SERIES[part-1]}</a>' if part > 1 else ""
    nxt = f'<a class="ec-fwd" href="{SLUGS[part+1]}.html">Next: Part&nbsp;{part+1}, {SERIES[part+1]} →</a>' if part < OF else ""
    return f'<div class="ec-next">{prev}{nxt}</div>'


# ---------- HTML helpers ----------
class Fig:
    def __init__(self):
        self.n = 0
        self.t = 0

    def figure(self, svg, caption):
        self.n += 1
        return (f'<figure class="fig"><div class="fig-body">{svg}</div>'
                f'<figcaption><b>Figure {self.n}.</b> {caption}</figcaption></figure>')

    def table(self, head, rows, caption, num_cols=None, foot=None, cls=""):
        self.t += 1
        num_cols = num_cols if num_cols is not None else list(range(1, len(head)))
        th = "".join(f'<th scope="col" class="{"num" if i in num_cols else ""}">{h}</th>' for i, h in enumerate(head))
        body = ""
        for r in rows:
            strong = isinstance(r, tuple) and len(r) == 2 and r[0] == "b"
            cells = r[1] if strong else r
            tds = "".join(f'<td class="{"num" if i in num_cols else ""}">{c}</td>' for i, c in enumerate(cells))
            body += f'<tr class="{"total" if strong else ""}">{tds}</tr>'
        tf = f'<p class="tnote">{foot}</p>' if foot else ""
        return (f'<div class="tbl {cls}"><table><caption class="tcap"><b>Table {self.t}.</b> {caption}</caption>'
                f'<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>{tf}</div>')


def callout(title, body, kind="key"):
    return f'<aside class="callout {kind}"><p class="ct">{title}</p>{body}</aside>'


def stats(items):
    """Key-number strip: items = [(value, label, note)]."""
    cells = "".join(f'<div class="st"><span class="sv">{v}</span><span class="sl2">{l}</span><span class="sn">{n}</span></div>' for v, l, n in items)
    return f'<div class="ec-stats" role="list">{cells}</div>'


def slider(id_, label, mn, mx, step, val, unit="", fmt="num"):
    return (f'<div class="sl"><label for="{id_}">{label}</label>'
            f'<input type="range" id="{id_}" min="{mn}" max="{mx}" step="{step}" value="{val}" data-fmt="{fmt}" data-unit="{unit}">'
            f'<output for="{id_}" id="{id_}_o"></output></div>')


def calc(title, intro, presets, sliders_html, outputs_html):
    pre = ('<div class="presets"><span>Load example:</span>'
           + "".join(f'<button type="button" data-preset="{k}">{html.escape(v)}</button>' for k, v in presets) + "</div>")
    return (f'<section class="calc" aria-label="{html.escape(title)}"><p class="calc-t">{title}</p>'
            f'<p class="calc-i">{intro}</p>{pre}<div class="calc-grid"><div class="calc-in">{sliders_html}</div>'
            f'<div class="calc-out" aria-live="polite">{outputs_html}</div></div></section>')


def kpi(id_, label, sub=""):
    s = f'<span class="ks">{sub}</span>' if sub else ""
    return f'<div class="kpi"><span class="kl">{label}</span><span class="kv" id="{id_}">–</span>{s}</div>'


# ---------- SVG helpers ----------
C = dict(navy="#0b2545", teal="#0e7f78", amber="#e9a23b", red="#c8553d", blue="#3d6fb6",
         grey="#8a94a6", light="#e8edf3", ink="#1d2733", mute="#5b6676", green="#2e8b57")


def svg_open(w, h, label):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="Inter, Segoe UI, Arial, sans-serif">')


def txt(x, y, s, size=13, fill=None, anchor="start", weight="400", italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill or C["ink"]}" '
            f'text-anchor="{anchor}" font-weight="{weight}"{st}>{s}</text>')


def rect(x, y, w, h, fill, rx=2, extra=""):
    if w < 0: x, w = x + w, -w
    if h < 0: y, h = y + h, -h
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" {extra}/>'


def line(x1, y1, x2, y2, stroke=None, sw=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke or C["grey"]}" stroke-width="{sw}"{d}/>'


def circle(x, y, r, fill, stroke="none", sw=0):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
