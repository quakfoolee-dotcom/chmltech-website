"""Canada SME outlook series, Part 6: the 2027 outlook (drivers, scenarios, watch-list, year-end checks, 90-day plan)."""
import data as D
from ecommon import (Fig, callout, stats, slider, calc, kpi, plink, cite, svg_open, txt, rect, line, circle, C)

SLUG = "canada-sme-outlook-2027"
TITLE = "Canada SME Outlook 2027: Three Scenarios, a Watch-List and a 90-Day Plan"
DESC = ("What 2027 could bring for Canadian SMEs: the forecasts, three scenarios, the dates to watch and a practical "
        "90-day plan, with a scenario stress test.")
AS_OF = "9 December 2026 for the Bank of Canada rate and 3 December 2026 for all other figures"
UPDATED = "2026-12-09"
TAGS = ["Canada economic outlook 2027", "SME outlook", "scenario planning", "Bank of Canada", "CEBA", "tariffs", "90-day plan"]
READ = 12

f = Fig()
F27 = [(n, b) for n, _, _, b, _ in D.FORECASTS]


def fig_range():
    w, h = 760, 250
    s = svg_open(w, h, "2027 real GDP growth: Finance Canada scenarios and institutional forecasts")
    x0, x1 = 60, 720
    lo, hi = 0.5, 2.5
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    lo_s, base, hi_s = D.FIN_SCEN_2027
    s += txt(x0, 20, "Finance Canada scenarios for 2027", 13, weight="700")
    s += rect(X(lo_s), 40, X(hi_s) - X(lo_s), 34, "#e3eef6", 6)
    for v, lab, col in ((lo_s, "Supply disruptions", C["red"]), (base, "Baseline", C["navy"]), (hi_s, "Stronger investment", C["teal"])):
        s += line(X(v), 36, X(v), 78, col, 3)
        s += txt(X(v), 96, f"{v:.1f}%", 13, col, "middle", "700")
        s += txt(X(v), 112, lab, 11.5, C["mute"], "middle")
    s += txt(x0, 148, "Institutional forecasts for 2027 (made September–October 2026)", 13, weight="700")
    s += line(x0, 182, x1, 182, C["light"], 2)
    pos = {}
    for n, b in F27:
        pos.setdefault(b, []).append(n)
    for b, names in pos.items():
        s += circle(X(b), 182, 8, C["teal"])
        for k, n in enumerate(names):
            short = n.split(" (")[0].replace(" private-sector survey", " survey").replace(" interim outlook", "")
            s += txt(X(b), 204 + k * 14, short, 11.5, C["ink"], "middle", "600")
        s += txt(X(b), 170, f"{b:.1f}%", 12, C["teal"], "middle", "700")
    for v in (0.5, 1.0, 1.5, 2.0, 2.5):
        s += txt(X(v), 246, f"{v:.1f}%", 11, C["mute"], "middle")
    return s + "</svg>"


EVENTS = [  # (day offset from 1 Dec 2026, date, label, kind)
    (3, "4 Dec", "OECD outlook, November jobs", "data"),
    (8, "9 Dec", "Bank of Canada raised rate to 2.75%", "rate"),
    (30, "31 Dec", "CEBA loans due", "cash"),
    (31, "1 Jan", "Threatened 50% US tariff on vehicles, parts, steel", "trade"),
    (57, "27 Jan", "Bank of Canada decision and forecast", "rate"),
    (62, "1 Feb", "Fuel excise back at half rate", "cost"),
    (92, "3 Mar", "Bank of Canada decision", "rate"),
    (121, "1 Apr", "Fuel excise back at full rate", "cost"),
]


def fig_timeline():
    w, h = 760, 380
    s = svg_open(w, h, "Dates to watch, December 2026 to April 2027")
    x0, x1, y = 40, 580, 175
    days = 151                       # 1 Dec 2026 to 1 May 2027
    X = lambda d: x0 + d / days * (x1 - x0)
    months = [(0, "Dec 2026"), (31, "Jan 2027"), (62, "Feb"), (90, "Mar"), (121, "Apr"), (151, "May")]
    s += rect(X(0), y - 3, X(days) - X(0), 6, C["light"], 3)
    for d, m in months:
        s += line(X(d), y - 10, X(d), y + 10, C["grey"], 1.2)
        s += txt(X(d), y + 26, m, 12, C["mute"], "middle", "600")
    col = {"rate": C["navy"], "cash": C["red"], "trade": C["red"], "cost": C["amber"], "data": C["blue"]}
    # labels run to the right of their own date; later events sit nearer the axis, so no leader line crosses a label
    up_lanes, dn_lanes = [40, 72, 104, 136], [328, 300, 272, 244]
    for i, (d, date, lab, kind) in enumerate(EVENTS):
        k = i // 2
        ly = up_lanes[k] if i % 2 == 0 else dn_lanes[k]
        end = ly + 6 if i % 2 == 0 else ly - 14
        s += line(X(d), y - 7 if i % 2 == 0 else y + 34, X(d), end, col[kind], 1.2, "3 3")
        s += circle(X(d), y, 7, col[kind], "#fff", 2)
        s += txt(X(d) - 2, ly, f"<tspan font-weight='700'>{date}</tspan>  {lab}", 12, C["ink"], "start")
    for k, (lab, c) in enumerate((("Interest rates", C["navy"]), ("Cash and trade deadlines", C["red"]), ("Costs", C["amber"]), ("Data", C["blue"]))):
        s += circle(48 + k * 175, 364, 6, c) + txt(60 + k * 175, 368, lab, 12)
    return s + "</svg>"


T_SCEN = f.table(
    ["", "Selective recovery (central case)", "Stronger recovery", "Weak growth, persistent inflation"],
    [["What has to happen", "Funded investment proceeds; no major new trade shock; energy prices ease slowly",
      "Trade clarity improves; projects move faster; new technology lifts real productivity",
      "Trade or shipping disruptions persist; borrowing stays costly; investment is deferred"],
     ["Growth reference", f"about {D.FIN_SCEN_2027[1]:.1f}% (Finance baseline)", f"about {D.FIN_SCEN_2027[2]:.1f}%", f"about {D.FIN_SCEN_2027[0]:.1f}%"],
     ["Who does well", "Contract-backed industrial, construction and technology suppliers", "Machinery, integration and manufacturing suppliers; fuel-intensive firms as fuel costs fall",
      "Energy producers in part; firms with strong cash and repeat customers"],
     ["Who struggles", "Consumer-facing firms that rely on price-sensitive households", "Few; some energy services if oil prices fall",
      "Exposed exporters, discretionary retail, firms with heavy floating-rate debt"],
     ["Early signals", "Steady orders, project awards on schedule", "Tariff relief or a trade deal; awards ahead of schedule; lower fuel prices",
      "New US tariffs on 1 January; higher rates; delayed awards; slower collections"]],
    f"Three planning scenarios for 2027. Growth references are the Department of Finance's baseline and scenarios{cite('fin_anx1')}; they show sensitivity, not the limits of what can happen.",
    num_cols=[], cls="prose")

T_PLAN = f.table(
    ["Window", "What to do", "Output you should have"],
    [["Days 1–30: set the baseline", "Build a rolling 13-week cash forecast. Confirm any CEBA repayment. Rank your top customers by exposure, margin and payment reliability. Re-price inputs hit by tariffs or fuel using current rules. Measure the time, errors and cost of one workflow you might automate.",
      "A cash forecast, a customer risk list, updated price lists, one process baseline"],
     ["Days 31–60: test demand and delivery", "Contact the prime contractors or project buyers relevant to you with a specific capability statement. Confirm qualification costs and award dates before hiring. Run one small AI or automation pilot with approved data, and compare it with a simpler software or process fix.",
      "Named opportunities with dates, a pilot result against the baseline"],
     ["Days 61–90: scale only what passes", "Expand the pilots that show net savings with acceptable errors. Tie equipment purchases to funded demand, committed financing and your actual tax position. Keep a downside plan for delayed awards and slow collections. Name an owner for vendors, security and change.",
      "A funded investment plan, a downside plan, named owners"]],
    "A 90-day plan for the start of 2027.", num_cols=[], cls="prose")

CALC = calc(
    "Calculator: stress-test your 2027 plan against three scenarios",
    "Enter your current figures and how much revenue you would expect to gain or lose in each scenario. "
    "The calculator shows profit before tax in each case and how far revenue can fall before you break even.",
    [("mfg", "Fabricator, $6M"), ("svc", "Services firm, $2M"), ("ret", "Retailer, $3M")],
    slider("rev", "Revenue in 2026", 0.5, 30, 0.5, 6, fmt="m") +
    slider("gm", "Gross margin (revenue less variable costs)", 10, 80, 1, 32, fmt="pct") +
    slider("fx", "Fixed costs per year (wages, rent, overhead)", 50, 15000, 50, 1500, fmt="k") +
    slider("debt", "Floating-rate borrowing", 0, 5000, 50, 1000, fmt="k") +
    slider("rch", "Rise in your borrowing rate in the weak case", 0, 3, 0.25, 1, fmt="pts") +
    slider("s1", "Revenue change, selective recovery", -20, 20, 1, 2, fmt="pct") +
    slider("s2", "Revenue change, stronger recovery", -20, 30, 1, 8, fmt="pct") +
    slider("s3", "Revenue change, weak growth", -40, 10, 1, -10, fmt="pct"),
    kpi("o_base", "Profit before tax in 2026") + kpi("o_s1", "Selective recovery") + kpi("o_s2", "Stronger recovery") +
    kpi("o_s3", "Weak growth", "includes the higher borrowing rate") +
    kpi("o_be", "Revenue drop that takes you to break-even"))

BODY = f"""
<p class="lead">Canada goes into 2027 positioned for a modest, uneven recovery. The best opportunities for SMEs are likely to come from specific investment programs and productivity gains rather than a broad consumer boom. Inflation that is still above target, trade restrictions and project delays remain real constraints.</p>
<p>This is the final part of a six-part series. {plink(1, 'Part 1')} set out the 2026 economy, and Parts&nbsp;2 to 5 covered {plink(2, 'tariffs')}, {plink(3, 'the federal budget')}, {plink(4, 'sectors')} and {plink(5, 'SME finances and AI')}. This part turns all of that into a plan: what forecasters expect, three scenarios, the dates to watch and what to do in the first 90 days of the year.</p>

{stats([(f"{D.FORECASTS[0][3]:.1f}%", "Bank of Canada 2027 growth", "October forecast"),
        (f"{min(x[3] for x in D.FORECASTS):.1f}–{max(x[3] for x in D.FORECASTS):.1f}%", "Range of 2027 forecasts", "five institutions"),
        (f"{D.BOC_CPI_2027[0]:.1f}%", "Bank of Canada 2027 inflation", "annual average"),
        (f"~{D.BOC_INV_2027_28}%", "Business investment growth", "a year, 2027–28"),
        ("&lt;1%", "Residential investment growth", "a year, 2027–28"),
        (f"{D.FIN_SCEN_2027[0]:.1f}%", "Finance downside case", "2027 growth")])}

<h2>What forecasters expect</h2>
<p>The Bank of Canada projects real GDP growth of {D.FORECASTS[0][3]:.1f}% in 2027{cite('boc_proj')}. Other published forecasts are lower: {D.FORECASTS[1][3]:.1f}% in the Budget's private-sector survey, {D.FORECASTS[3][3]:.1f}% from the Parliamentary Budget Officer and {D.FORECASTS[4][3]:.1f}% from the OECD{cite('fin_anx1', 'oecd_sep')}. All were made before the 30 November national accounts, which showed stronger growth in mid-2026 than expected (see {plink(1, 'Part 1')}).</p>
{f.figure(fig_range(), f"2027 real GDP growth: the Department of Finance's baseline and two scenarios (top) and five institutional forecasts (bottom). The Budget survey and the IMF both forecast 1.7%.{cite('fin_anx1', 'boc_proj', 'oecd_sep')}")}
<p>The composition matters more than the total. The Bank expects business investment to grow about {D.BOC_INV_2027_28}% a year on average in 2027 and 2028, supported by tax incentives, energy activity, AI adoption and major projects. It expects residential investment to grow by less than {D.BOC_RES_2027_28}% a year{cite('boc_outlook')}. For a supplier, that contrast says more than the headline: work tied to equipment, energy, data centres and public projects is better supported than work tied to new housing or household spending.</p>
{callout('Keep forecasts and assumptions together', f'<p>The Bank projects 2027 inflation at {D.BOC_CPI_2027[0]}% on an annual-average basis ({D.BOC_CPI_2027[1]}% by the fourth quarter), while the Budget survey has {D.BUDGET_CPI_2027}%{cite("boc_proj", "fin_anx1")}. Mixing one institution\'s growth forecast with another\'s inflation or interest-rate assumptions creates a planning case that no one actually forecast. Pick one source for your central case and use the others as sensitivities.</p>', 'note')}

<h2>Four forces that will shape 2027</h2>
<h3>1. Trade</h3>
<p>US tariffs are the largest single risk. After talks broke down in August, the US President said tariffs on all Canadian cars, trucks, auto parts and steel would rise to 50% on 1 January 2027{cite('us_jan27')}. Whether and how that is applied is the first big test of the year. On the import side, Ottawa has extended its general relief from Canada's counter-tariffs to {D.REMISSION_TO} and widened it to more goods used in manufacturing and resource industries, while phasing out relief on some goods made in Canada{cite('fin_tariff')}. Eligibility is product by product and use by use. {plink(2, 'Part 2')} explains how to check your own lines.</p>
<h3>2. Energy and fuel costs</h3>
<p>Energy drove most of 2026's inflation. The federal fuel excise tax, suspended since April 2026, returns at half rate on {D.FUEL_HALF} and in full on {D.FUEL_FULL}{cite('fuel')}. That adds about 5 cents a litre on gasoline in February and 10 cents from April (2 cents, then 4 cents, on diesel), before any change in world oil prices. Lower oil would help carriers, manufacturers and households, but would cut energy producers' cash flow and provincial revenues. High energy prices do not help every region equally.</p>
<h3>3. Interest rates</h3>
<p>The Bank of Canada raised its rate to {D.RATE_PREV:.2f}% in October{cite('boc_rate')} and to {D.RATE:.2f}% on 9 December, which puts it in the middle of the range the Bank considers neutral, neither stimulating nor restraining the economy{cite('boc_dec', 'boc_dec_os')}. Its next decisions are on 27 January and 3 March 2027{cite('boc_2027')}. Budget with the rate your lender actually offers, including your credit spread, and stress-test a further one-percentage-point rise and slower collections. Longer-term borrowing costs can stay high even when the policy rate does not move.</p>
<h3>4. Public investment and tax incentives</h3>
<p>Budget 2026's proposed Productivity Mega Deduction would permanently allow immediate write-off of most new capital investment. It is in Bill C-43, introduced on 26 November, and is not yet law{cite('fin_c43', 'parl_c43')}. Immediate expensing brings a deduction forward; it does not refund the purchase price, and a business with little taxable income gets less cash benefit right away. Evaluate a project on its own returns first, then add the tax effect. {plink(3, 'Part 3')} covers the details.</p>

<h2>Three scenarios for 2027</h2>
<p>A single forecast hides the decisions that matter. Three scenarios cover the realistic range for most SMEs:</p>
{T_SCEN}
<p>The selective recovery is the central case: growth near the forecasts, but concentrated in contract-backed work. In the stronger case, a trade agreement or faster project approvals would release manufacturing investment, especially in Ontario and Quebec. In the weak case, new tariffs or another energy shock would keep inflation high, push rates up and delay investment. Working capital would tighten for almost everyone.</p>
{callout('Plan for the central case, prepare for the weak one', '<p>Set your budget on the central case. Then write down, in advance, the two or three actions you would take if the early signals of the weak case appear: which costs you would defer, which customers you would chase for payment, which hires you would pause. A plan decided calmly in December works better than one improvised in March.</p>', 'warn')}

{CALC}

<h2>Dates to watch</h2>
<p>Several decisions in the first four months of 2027 will show which scenario is unfolding:</p>
{f.figure(fig_timeline(), f"Dates to watch, December 2026 to April 2027, with the distance between them to scale. Sources: Bank of Canada schedule, Finance Canada, CEBA program, public statements on US tariffs.{cite('boc_2027', 'fuel', 'ceba', 'us_jan27')}")}
<p>Beyond April, keep an eye on whether the Mega Deduction passes, on project award dates in your sector, and on the quarterly GDP and monthly jobs releases. Each Bank of Canada decision is a moment to refresh your financing assumptions, not only the headline rate.</p>

<h2>Before 31 December: three year-end checks</h2>
<ol>
<li><b>CEBA.</b> Eligible CEBA term loans, which have carried 5% interest since January 2024, are due in full on {D.CEBA_DUE}. Loans not repaid after the deadline go to collections{cite('ceba')}. Confirm your balance and repayment with your lender now. If you cannot repay, talk to your lender or a licensed insolvency trustee early. Default leads to collection, which is not automatically an insolvency.</li>
<li><b>Landed costs.</b> Before quoting fixed prices for 2027, recheck the tariff treatment and any relief on your main inputs, with a dated landed-cost calculation. Relief for some goods ends on fixed dates{cite('fin_tariff')}.</li>
<li><b>Capital timing.</b> If you plan equipment purchases, confirm with your accountant how the proposed expensing rules would apply to your specific assets and tax position. Do not buy only for the deduction.</li>
</ol>

<h2>A 90-day plan for the start of 2027</h2>
<p>The plan below works in any of the three scenarios. It builds the information you need first, tests opportunities before committing money, and scales only what proves itself.</p>
{T_PLAN}
<p>Financing for technology projects is available. BDC's LIFT program, launched in April 2026 with a ${D.LIFT_ENVELOPE} million envelope, pairs advisory support with loans from $25,000 to $5 million{cite('bdc_lift')}. It is a loan, not a grant, so check the current terms and your ability to service the debt. Our <a href="../funding.html#match">Funding Match</a> lists the programs your business may qualify for, and the <a href="../digital-assessment.html">Digital Assessment</a> helps you pick which technology to start with.</p>
<h3>Governance is part of the plan</h3>
<p>If your pilots use AI, decide up front what data may go into a tool, who can access it, how long it is kept and how a wrong output can be challenged. Canada's privacy regulators set out these expectations for generative AI{cite('opc_ai')}. Test what an AI system is allowed to see and do, not only whether its answers are accurate. {plink(5, 'Part 5')} and our <a href="../cyber-readiness-assessment.html">Cyber Readiness Assessment</a> go further.</p>

<h2>What to track every month</h2>
<ul>
<li><b>Demand quality:</b> repeat orders, cancellations, customer concentration and gross margin. Sales that grow only because prices rose can hide falling volumes.</li>
<li><b>Pipeline:</b> an opportunity becomes real when a customer issues a funded work package with delivery and payment dates, not when a program is announced.</li>
<li><b>Cash:</b> days to collect, days of inventory and days to pay. Our <a href="cash-conversion-cycle-for-smes.html">cash conversion cycle article</a> has a monthly scorecard.</li>
<li><b>Costs:</b> fuel, freight and borrowing costs against your price list.</li>
</ul>

<h2>Key takeaways</h2>
<ul>
<li>Forecasts for 2027 run from {min(x[3] for x in D.FORECASTS):.1f}% to {max(x[3] for x in D.FORECASTS):.1f}% growth. Business investment is expected to grow about {D.BOC_INV_2027_28}% a year; housing investment very little.</li>
<li>Plan on a selective recovery, but write down in advance what you would do if new tariffs, higher rates or delayed projects signal the weak case.</li>
<li>Watch 1 January (US tariffs), the 27 January and 3 March rate decisions, and the return of the fuel excise tax on 1 February and 1 April.</li>
<li>Before year-end: settle CEBA, recheck landed costs and confirm how proposed expensing would apply before buying equipment.</li>
<li>Use the first 90 days to set a baseline, test opportunities and scale only what passes.</li>
</ul>
<p>That completes the series. Start again with {plink(1, 'Part 1, the 2026 economy')}, or <a href="../book.html">book a strategy call</a> to turn these scenarios into your own 2027 plan.</p>
"""

SCRIPT = """
const presets={mfg:{rev:6,gm:32,fx:1500,debt:1000,rch:1,s1:2,s2:8,s3:-10},svc:{rev:2,gm:60,fx:1000,debt:150,rch:1,s1:3,s2:8,s3:-8},ret:{rev:3,gm:38,fx:950,debt:400,rch:1,s1:0,s2:4,s3:-12}};
function update(){const R=val('rev')*1e6,g=val('gm')/100,F=val('fx')*1000,Dt=val('debt')*1000,r=val('rch')/100;
 const prof=x=>R*(1+x)*g-F; const base=prof(0), p1=prof(val('s1')/100), p2=prof(val('s2')/100), p3=prof(val('s3')/100)-Dt*r;
 const cls=v=>v<0?'bad':'good'; const s=v=>fmt.money(v);
 put('o_base',s(base),cls(base));put('o_s1',s(p1),cls(p1));put('o_s2',s(p2),cls(p2));put('o_s3',s(p3),cls(p3));
 const be=base>0&&g>0?base/(R*g):0; put('o_be',base>0?'−'+fmt.pct(be).replace('−',''):'Already below break-even',base>0?'':'bad');}
wireCalc(update,presets);
"""
