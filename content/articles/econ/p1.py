"""Canada SME outlook series, Part 1: the 2026 economy (growth, population, prices, rates, jobs, governments, SME mood)."""
import data as D
from ecommon import (Fig, callout, stats, slider, calc, kpi, plink, cite, svg_open, txt, rect, line, circle, C)

SLUG = "canadian-economy-2026-what-it-means-for-smes"
TITLE = "Canada's Economy in 2026: A Split-Screen Year and What It Means for SMEs"
DESC = ("Canada avoided recession in 2026, but an energy shock, two rate hikes, near-zero population growth and a "
        "regional split shape the year for SMEs.")
AS_OF = "9 December 2026 for the Bank of Canada rate and 3 December 2026 for all other figures"
UPDATED = "2026-12-09"
TAGS = ["Canadian economy 2026", "Canada GDP", "inflation", "Bank of Canada", "interest rates", "SME outlook", "provincial budgets"]
READ = 11

f = Fig()


def fig_gdp():
    w, h = 760, 300
    s = svg_open(w, h, "Canada real GDP growth by quarter, annualized, Q2 2025 to Q3 2026")
    x0, x1, top, bot = 70, 740, 30, 250
    lo, hi = -2.0, 5.0
    Y = lambda v: bot - (v - lo) / (hi - lo) * (bot - top)
    for v in (-2, -1, 0, 1, 2, 3, 4, 5):
        s += line(x0, Y(v), x1, Y(v), C["ink"] if v == 0 else C["light"], 1.2 if v == 0 else 1)
        s += txt(x0 - 8, Y(v) + 4, f"{v:+.0f}%".replace("-", "−") if v else "0%", 11, C["mute"], "end")
    n = len(D.GDP_Q)
    slot = (x1 - x0) / n
    for i, (q, v) in enumerate(D.GDP_Q):
        cx = x0 + slot * (i + .5)
        col = C["red"] if v < 0 else (C["teal"] if q.endswith("2026") else C["blue"])
        s += rect(cx - 32, Y(0), 64, Y(v) - Y(0), col)
        s += txt(cx, Y(v) - 7 if v >= 0 else Y(v) + 17, f"{v:+.1f}%".replace("-", "−"), 13, C["ink"], "middle", "700")
        s += txt(cx, 274, q, 12.5, C["ink"], "middle", "600")
    s += txt(x0, 18, "Real GDP, quarterly change at annual rates", 12.5, C["mute"])
    return s + "</svg>"


def fig_forecasts():
    w, h = 760, 290
    s = svg_open(w, h, "2026 and 2027 real GDP growth forecasts by institution")
    x0, x1 = 300, 730
    lo, hi = 0.5, 2.5
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    top = 46
    for v in (0.5, 1.0, 1.5, 2.0, 2.5):
        s += line(X(v), top - 10, X(v), 262, C["light"])
        s += txt(X(v), 280, f"{v:.1f}%", 11, C["mute"], "middle")
    s += circle(310, 18, 6, C["navy"]) + txt(322, 22, "2026", 12.5, weight="600")
    s += circle(380, 18, 6, C["teal"]) + txt(392, 22, "2027", 12.5, weight="600")
    for i, (name, vint, a, b, _) in enumerate(D.FORECASTS):
        y = top + 12 + i * 44
        s += txt(20, y + 1, name, 13.5, weight="600")
        s += txt(20, y + 17, vint, 11.5, C["mute"])
        s += line(X(a), y + 4, X(b), y + 4, C["grey"], 2)
        s += circle(X(a), y + 4, 7, C["navy"]) + circle(X(b), y + 4, 7, C["teal"])
        s += txt(X(a) - 12, y + 8, f"{a:.1f}", 12, C["navy"], "end", "700")
        s += txt(X(b) + 12, y + 8, f"{b:.1f}", 12, C["teal"], "start", "700")
    return s + "</svg>"


def fig_cpi():
    w, h = 760, 270
    s = svg_open(w, h, "Consumer price inflation by measure, October 2026, against the 2% target")
    x0, x1 = 230, 560
    hi = 5.0
    X = lambda v: x0 + min(v, hi) / hi * (x1 - x0)
    top = 26
    for v in range(0, 6):
        s += line(X(v), top - 6, X(v), 232, C["light"])
        s += txt(X(v), 250, f"{v}%", 11, C["mute"], "middle")
    s += line(X(2), top - 10, X(2), 232, C["red"], 1.6, "5 4")
    s += txt(X(2) + 5, top - 12, "2% target", 11.5, C["red"], "start", "600")
    for i, (name, v) in enumerate(D.CPI):
        y = top + i * 40
        col = C["amber"] if name == "Gasoline" else (C["navy"] if name == "All items" else C["blue"])
        s += txt(x0 - 10, y + 19, name, 13.5, C["ink"], "end", "700" if name == "All items" else "400")
        s += rect(x0, y + 4, X(v) - x0, 24, col)
        if v > hi:
            bx = X(hi) - 30          # break mark on the off-scale bar
            s += f'<path d="M{bx},{y+1} l8,0 l-6,30 l-8,0 Z" fill="#fff"/>'
            s += txt(X(hi) + 8, y + 21, f"{v:.1f}% (off scale)", 13, C["ink"], "start", "700")
        else:
            s += txt(X(v) + 8, y + 21, f"{v:.1f}%", 13, C["ink"], "start", "700").replace("<text ", '<text paint-order="stroke" stroke="#fff" stroke-width="4" ')
    return s + "</svg>"


def fig_fiscal():
    w, h = 760, 300
    s = svg_open(w, h, "Budget balances for fiscal 2026-27: federal government and four largest provinces")
    x0, x1 = 290, 650
    lo, hi = -70, 24
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    top = 30
    for v in (-60, -40, -20, 0):
        s += line(X(v), top - 8, X(v), 262, C["ink"] if v == 0 else C["light"], 1.2 if v == 0 else 1)
        s += txt(X(v), 280, f"−${-v}B" if v else "$0", 11, C["mute"], "middle")
    s += txt(X(10), 280, "+$10B", 11, C["mute"], "middle") + line(X(10), top - 8, X(10), 262, C["light"])
    for i, (name, v, when, _) in enumerate(D.FISCAL):
        y = top + i * 46
        s += txt(20, y + 14, name, 13.5, weight="700")
        s += txt(20, y + 31, when, 11.5, C["mute"])
        col = C["teal"] if v > 0 else C["red"]
        s += rect(X(0), y + 4, X(v) - X(0), 26, col)
        lab = f"+${v:.1f}B surplus" if v > 0 else f"−${-v:.1f}B"
        if v > 0:
            s += txt(X(v) + 6, y + 22, lab, 13, C["teal"], "start", "700")
        else:
            s += txt(X(v) - 6, y + 22, lab, 13, C["ink"], "end", "700") if X(v) - x0 > 60 else txt(X(v) + 6, y + 22, lab, 13, "#fff", "start", "700")
    return s + "</svg>"


T_FISCAL = f.table(
    ["Government", "2026–27 balance", "Earlier projection", "Source and date"],
    [["Federal government", "−$62.3B", f"about ${D.FED_SPRING_GAP:.0f}B higher in the spring", "Budget 2026, 5 November" + cite("fin_anx1")],
     ["Ontario", "−$16.9B", "−$13.8B (budget, March)", "Fall Economic Outlook and Fiscal Review, 29 October" + cite("on_fes", "on_mega")],
     ["British Columbia", "−$13.8B", "−$13.3B (budget, February)", "First Quarterly Report, 14 September" + cite("bc_q1")],
     ["Quebec", "−$7.7B", "−$8.6B (budget, March)", "Pre-election report; fall update pending" + cite("qc_dj", "qc_rbc")],
     ["Alberta", "+$8.5B", "−$9.4B (budget), +$2.0B (August update)", "Second-quarter update, 26 November" + cite("ab_q2")]],
    "Budget balances for fiscal 2026–27, each from the latest update published by that government.", num_cols=[1])

CALC = calc(
    "Calculator: how hard does the 2026 cost squeeze hit your margin?",
    "Higher energy prices, a higher borrowing rate and general cost inflation land at the same time. Set your own figures to see "
    "the extra cost per year and the price increase that would cover it, assuming your sales volume holds.",
    [("dist", "Distributor, $8M"), ("rest", "Restaurant, $1.5M"), ("truck", "Trucking firm, $4M")],
    slider("rev", "Annual revenue", 0.5, 30, 0.5, 8, fmt="m") +
    slider("mg", "Profit margin before tax, before the changes", 1, 25, 0.5, 6, fmt="pct1") +
    slider("en", "Fuel and energy as a share of revenue", 0, 30, 0.5, 3, fmt="pct1") +
    slider("ech", "Change in fuel and energy prices", -30, 60, 1, 25, fmt="pct") +
    slider("debt", "Floating-rate borrowing (line of credit, loans)", 0, 5000, 50, 1200, fmt="k") +
    slider("rch", "Rise in your borrowing rate", 0, 3, 0.25, 1, fmt="pts") +
    slider("oc", "Rise in all your other costs (wages, materials, rent)", 0, 8, 0.1, 2.5, fmt="pct1") +
    slider("px", "Price increase you can pass on", 0, 10, 0.1, 2.9, fmt="pct1"),
    kpi("o_en", "Extra fuel and energy cost per year") + kpi("o_int", "Extra interest per year") +
    kpi("o_oc", "Extra other costs per year") +
    kpi("o_need", "Price increase needed to cover all three", "as % of revenue") +
    kpi("o_net", "Change in profit before tax", "after your price increase") +
    kpi("o_mg", "Profit margin after the changes", "before tax"))

BODY = f"""
<p class="lead">For Canada's {D.SME_COUNT} small and medium-sized employers{cite('ised_kss')}, 2026 has been a split-screen year. The national numbers look steady: no recession, inflation near 3%, unemployment under 7%. Underneath, an energy price shock, US tariffs, a near-stop in population growth and a federal budget built around business investment are pulling industries and regions in opposite directions.</p>
<p>This is Part 1 of a six-part series on what the Canadian economy means for SMEs in 2026 and 2027. It sets out the economic starting point. {plink(2, 'Part 2')} covers tariffs and trade, {plink(3, 'Part 3')} the federal budget, {plink(4, 'Part 4')} sector by sector, {plink(5, 'Part 5')} SME finances and AI adoption, and {plink(6, 'Part 6')} the 2027 outlook.</p>

{stats([(f"{D.GDP_Q[-1][1]:+.1f}%", "Real GDP, Q3 2026", "annualized"),
        (f"{D.CPI[0][1]:.1f}%", "Inflation, October", "2.0% excluding energy"),
        (f"{D.RATE:.2f}%", "Bank of Canada rate", "raised 9 December"),
        (f"{D.UNEMP:.1f}%", "Unemployment, October", f"wages +{D.WAGE_YY:.1f}% a year"),
        (f"+{D.POP_PCT:.1f}%", "Population growth", "year to 1 July"),
        (f"{D.CFIB_3M:.1f}", "CFIB 3-month confidence", "below 50 = more pessimists")])}

<h2>Growth: no recession, but uneven momentum</h2>
<p>Early in the year Canada looked close to a technical recession, defined as two quarters of falling output. Revised data rule that out. On the figures released on 30 November, output fell at an annual rate of 0.6% in the fourth quarter of 2025, then grew in every quarter of 2026: 0.9% in the first, a strong 4.1% in the second and 2.2% in the third{cite('sc_gdp_t3')}. The third-quarter result beat most forecasts.</p>
{f.figure(fig_gdp(), f"Real GDP growth by quarter, annualized, as published by Statistics Canada on 30 November 2026. Earlier estimates of these quarters were different: the second quarter was first reported at 3.3%, and the first quarter at a small decline.{cite('sc_gdp_t3')}")}
<p>The composition matters more to an SME than the headline. In the third quarter, government investment in non-residential buildings such as hospitals and universities rose {D.GOV_NONRES_INV}%, and household spending rose {D.HH_SPEND_Q3}%, helped by purchases of trucks and SUVs. Exports and imports both fell as trade tensions with the United States flared again, and business spending on machinery and equipment fell. Households kept spending partly by saving less: the saving rate dropped to {D.SAVING_RATE_Q3:.1f}%. And the quarter ended weakly, with GDP down {abs(D.GDP_SEP_MOM)}% in September alone{cite('sc_gdp_q3')}.</p>
<p>So the economy is growing, but on public spending and thinner household savings, not on exports or private investment. A positive GDP quarter does not mean demand is improving for every business.</p>
<h3>What forecasters expect</h3>
<p>Forecasters agree that 2026 as a whole will come in at about 1%, and expect a pickup in 2027. They differ on how much:</p>
{f.figure(fig_forecasts(), f"Annual-average real GDP growth forecasts for 2026 (navy) and 2027 (teal), with the month each was made. All predate the 30 November national accounts.{cite('boc_proj', 'fin_anx1', 'oecd_sep')}")}
<p>The 2027 forecasts run from {min(x[3] for x in D.FORECASTS):.1f}% to {max(x[3] for x in D.FORECASTS):.1f}%. The Department of Finance's own scenarios put 2027 at {D.FIN_SCEN_2027[0]:.1f}% if global supply disruptions persist and {D.FIN_SCEN_2027[2]:.1f}% if investment comes through faster, against a {D.FIN_SCEN_2027[1]:.1f}% baseline{cite('fin_anx1')}. Treat the spread as a reference for planning, not a promise: {plink(6, 'Part 6')} turns it into scenarios.</p>
{callout('Plan on your own orders, not the national average', '<p>National GDP is an average of very different stories. A firm selling to hospitals, utilities or defence contractors may be busier than ever while a firm exporting auto parts or selling to households is in a downturn. Build next year\'s sales plan from your own order book, quotes and customer budgets, and use the national forecasts only as a cross-check.</p>', 'note')}

<h2>Population: a customer base that has almost stopped growing</h2>
<p>Annual population growth peaked at {D.POP_PCT_PEAK}% in the year to July 2024. Cuts to temporary residents have reversed that. In the year to 1 July 2026 the population grew by {D.POP_GROWTH:,} people, or {D.POP_PCT}%, to about 41.8 million. That is the slowest percentage growth since 1915–16. The number of non-permanent residents fell by {-D.NPR_CHG:,}{cite('sc_pop')}.</p>
<p>Earlier, preliminary estimates had shown the population shrinking{cite('hca_pop')}. Statistics Canada's September revision turned that into a near-pause, but the business message is the same. For a consumer-facing SME, especially in rental housing, student services, quick-service food and entry-level retail, the market is no longer growing by itself. Growth now has to come from winning share, raising spend per customer or selling into new markets.</p>

<h2>Prices and interest rates: an energy shock, not an overheating economy</h2>
<p>Consumer prices rose {D.CPI[0][1]}% in the year to October, the same as in September. Most of the gap above the Bank of Canada's 2% target is energy. Gasoline was up {D.CPI[-1][1]}% on a year earlier, partly because prices had fallen sharply in October 2025. Excluding energy, inflation was {D.CPI[1][1]:.1f}%{cite('sc_cpi')}, and excluding both food and energy it was {D.CPI[2][1]}%{cite('adv_cpi')}.</p>
{f.figure(fig_cpi(), f"Year-over-year inflation by measure, October 2026. Gasoline's increase is far off the scale and is partly a base effect from a sharp price drop a year earlier.{cite('sc_cpi')}")}
<p>The price pressure is narrow, but the Bank of Canada decided it could not ignore it. On 28 October it raised its policy rate by a quarter point to {D.RATE_PREV:.2f}%, its first increase since 2023, to reduce the risk that high energy prices spread to other prices{cite('boc_rate')}. On 9 December it raised it again, to {D.RATE:.2f}%, the middle of the range it considers neutral. It pointed to growth of 2.4% at an annual pace over the first three quarters, after upward revisions, which leaves less slack in the economy, and expects growth to slow in the fourth quarter as new US tariffs weigh on exports{cite('boc_dec', 'boc_dec_os')}. The Bank projects inflation for 2027 at {D.BOC_CPI_2027[0]}% on an annual-average basis and {D.BOC_CPI_2027[1]}% by the fourth quarter; the Budget's private-sector survey has a much lower {D.BUDGET_CPI_2027}%{cite('boc_proj', 'fin_anx1')}. The next rate decision, with a new full forecast, is on {D.RATE_NEXT}.</p>
{callout('What the rate hikes mean in practice', f'<p>Most SME borrowing (operating lines, floating-rate term loans, equipment leases that reset) is priced off prime, which follows the policy rate. The two hikes add half a point, or $5,000 a year on every $1 million borrowed. The bigger risk is the direction: budget with the rate your lender actually offers, then stress-test a further one-percentage-point rise. That is a planning sensitivity, not a forecast.</p>', 'warn')}

<h2>Jobs and wages: slack and shortages at the same time</h2>
<p>The unemployment rate rose to {D.UNEMP}% in October, its second monthly increase, as more people looked for work and employment was flat. Average hourly wages were up {D.WAGE_YY}% on a year earlier{cite('sc_lfs')}, below the {D.CPI[0][1]}% inflation rate. In other words, the typical worker's pay is losing purchasing power, which weighs on discretionary spending.</p>
<p>That does not make hiring easy. Shortages of skilled trades, technicians and experienced staff persist in many regions even as entry-level applicants are plentiful. Self-employment was up {D.SELF_EMP_YY:,} on a year earlier{cite('sc_lfs')}, a sign that some people are building their own work rather than waiting for a job. For SMEs the practical result is a two-tier labour market: more choice for general roles, continued competition for specialists.</p>

<h2>Governments: Ottawa spends, the provinces split</h2>
<p>Higher oil prices have lifted government revenues, but Ottawa is putting the windfall to work rather than closing its deficit. Budget 2026, tabled on 5 November, projects a federal deficit of $62.3 billion for 2026–27, about ${D.FED_SPRING_GAP:.0f} billion lower than projected in the spring, with large new measures for business investment that {plink(3, 'Part 3')} covers in detail{cite('fin_anx1')}.</p>
<p>The provinces show the split screen most clearly. Alberta, the oil-producing province, has swung from a $9.4 billion deficit in its spring budget to a projected $8.5 billion surplus{cite('ab_q2')}. Ontario, hit hardest by US tariffs on autos, steel and other manufactured goods, has widened its deficit to $16.9 billion{cite('on_fes')}. British Columbia's deficit forecast rose to $13.8 billion at its first quarterly update{cite('bc_q1')}. Quebec's pre-election report cut its projected deficit to $7.7 billion from $8.6 billion in the March budget; a new government elected in October has yet to publish its first fiscal update{cite('qc_dj')}.</p>
{f.figure(fig_fiscal(), f"Budget balances for fiscal 2026–27 in billions of dollars, from each government's latest update. The updates were released on different dates, shown under each name.{cite('fin_anx1', 'on_fes', 'bc_q1', 'qc_rbc', 'ab_q2')}")}
{T_FISCAL}
<p>Two points follow for SMEs. First, public money is flowing to investment: hospitals, universities, defence, energy and housing-enabling infrastructure, plus federal and Ontario tax measures that reward buying equipment. Second, the regional picture is not one economy. A supplier with customers in Alberta and northern resource regions faces different demand from one serving southern Ontario manufacturing, even in the same industry.</p>

<h2>Small business mood: better about 2027, cautious about this winter</h2>
<p>The Canadian Federation of Independent Business (CFIB) surveys its members every month. In November its 12-month confidence index rose {D.CFIB_12M_CHG} points to {D.CFIB_12M}, but its 3-month index stayed at {D.CFIB_3M}, below the 50 mark that separates optimists from pessimists. Owners plan average price increases of {D.CFIB_PRICE_PLANS}% over the next year, still elevated. Hiring plans ({D.CFIB_HIRE}% of firms) remain below layoff plans ({D.CFIB_LAYOFF}%){cite('cfib_nov')}. The survey reflects {D.CFIB_N} member responses collected from 3 to 9 November, so it measures expectations, not results.</p>
<p>The pattern makes sense against the data above: owners expect the investment pipeline to help next year, while fuel costs, softer consumer spending and tariffs weigh on the months ahead.</p>

{CALC}

<h2>What this means for your business</h2>
<p>The 2026 economy rewards firms that know their own exposure and plan on their own numbers. Five practical steps:</p>
<ol>
<li><b>Re-price for energy and freight.</b> Check which of your costs move with fuel: delivery, inbound freight, heating, packaging, petroleum-based inputs. If your quotes were set a year ago, they may no longer cover them. The calculator above shows the size of the gap: in the distributor example, a 2.9% price increase does not quite cover energy, interest and 2.5% general cost inflation together.</li>
<li><b>Budget at your actual borrowing rate, plus a stress case.</b> Use the rate your lender offers, then test one percentage point more and a slower collection period. Our {'<a href="operating-working-capital-for-smes.html">working capital series</a>'} shows how to free cash from receivables and inventory before you need to borrow more.</li>
<li><b>Map your customers by region and sector.</b> Sales to public projects, energy and defence supply chains behave differently from sales to households and exporters. Know which share of your revenue sits on each side of the split.</li>
<li><b>Watch real wages if you sell to consumers.</b> With pay growth below inflation and population growth near zero, volume growth will be hard. Focus on retention, repeat purchases and spend per customer.</li>
<li><b>Look at the investment incentives now.</b> Federal and provincial measures reward equipment and technology purchases. {plink(3, 'Part 3')} explains them, and our <a href="../funding.html#match">Funding Match</a> shows which programs your business may qualify for.</li>
</ol>

<h2>Key takeaways</h2>
<ul>
<li>Canada grew in every quarter of 2026: 0.9%, 4.1% and 2.2% annualized. There was no recession, but third-quarter growth leaned on public investment and lower household saving.</li>
<li>Forecasters expect about 1% growth for 2026 and between {min(x[3] for x in D.FORECASTS):.1f}% and {max(x[3] for x in D.FORECASTS):.1f}% for 2027.</li>
<li>Inflation is {D.CPI[0][1]}%, driven by energy; excluding energy it is {D.CPI[1][1]:.1f}%. The Bank of Canada raised its rate twice, to {D.RATE:.2f}% on 9 December; the next decision is on {D.RATE_NEXT}.</li>
<li>Population growth has slowed to {D.POP_PCT}%, the lowest since 1915–16, so consumer markets are barely growing.</li>
<li>Wages (+{D.WAGE_YY}%) trail inflation, while specialist skills stay scarce.</li>
<li>Government finances have split: Alberta expects an $8.5 billion surplus while Ontario, British Columbia and Quebec run deficits, and Ottawa is spending its oil windfall on investment.</li>
</ul>
<p><b>Next:</b> {plink(2, 'Part 2, Tariffs and trade')} looks at the US tariffs that explain much of the split: which products they hit, what CUSMA still protects, and how SMEs can check their own exposure.</p>
"""

SCRIPT = """
const presets={dist:{rev:8,mg:6,en:3,ech:25,debt:1200,rch:1,oc:2.5,px:2.9},rest:{rev:1.5,mg:5,en:5,ech:25,debt:300,rch:1,oc:3,px:2.9},truck:{rev:4,mg:7,en:22,ech:25,debt:1500,rch:1,oc:2.5,px:2.9}};
function update(){const R=val('rev')*1e6,m=val('mg')/100,e=val('en')/100,pe=val('ech')/100,Dt=val('debt')*1000,r=val('rch')/100,oc=val('oc')/100,p=val('px')/100;
 const other=Math.max(0,R*(1-m-e)), dE=R*e*pe, dI=Dt*r, dO=other*oc, need=(dE+dI+dO)/R, gain=R*p, net=gain-dE-dI-dO, newR=R*(1+p), newM=(R*m+net)/newR;
 put('o_en',fmt.money(dE),dE>0?'bad':'good');put('o_int',fmt.money(dI),dI>0?'bad':'');put('o_oc',fmt.money(dO),dO>0?'bad':'');
 put('o_need',need>0?fmt.pct(need):'None','');
 put('o_net',(net>=0?'+':'')+fmt.money(net),net<0?'bad':'good');put('o_mg',fmt.pct(newM),newM<m?'bad':'good');}
wireCalc(update,presets);
"""
