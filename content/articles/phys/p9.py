"""Physical AI series, Part 9: cost, payback and a 90-day pilot. Every computed number comes from pmodel."""
import html, json
import pcommon as P, pmodel as M

SOURCES = {
 "p9_sb": ("Standard Bots: How much do robots cost? 2026 price breakdown (a robot maker&rsquo;s own guide, prices in US dollars, read December 2026)", "https://standardbots.com/articles/how-much-do-robots-cost"),
 "p9_binzel": ("ABICOR BINZEL: Cobot welder price, how much will it really cost? (March 2025, US blog of a welding-torch maker)", "https://blog.binzel-abicor.com/usa/cobot-welder-price-how-much-will-it-really-cost"),
 "p9_rent": ("The New York Times, republished by The Star: Rented robots get the worst jobs and help factories keep the humans (August 2025)", "https://www.thestar.com.my/tech/tech-news/2025/08/27/rented-robots-get-the-worst-jobs-and-help-factories-keep-the-humans"),
 "p9_cru": ("Crucible Capital: Reshaping a broken industrial robot market (May 2026, essay by an investor promoting a robot rental company)", "https://cruciblecapital.substack.com/p/reshaping-a-broken-industrial-robot"),
 "p9_boc": ("Bank of Canada: Daily exchange rates (US$1 = CA$1.4394 on December 21, 2026)", "https://www.bankofcanada.ca/rates/exchange/daily-exchange-rates/"),
 "p9_irap": ("National Research Council Canada: NRC IRAP, financial support for technology innovation", "https://nrc.canada.ca/en/support-technology-innovation/financial-support-technology-innovation"),
 "p9_cra": ("Canada Revenue Agency: Scientific Research and Experimental Development tax incentives (page dated October 2026)", "https://www.canada.ca/en/revenue-agency/services/scientific-research-experimental-development-tax-incentive-program.html"),
 "p9_rtri": ("PacifiCan: Regional Tariff Response Initiative in British Columbia, who can apply", "https://www.canada.ca/en/pacific-economic-development/services/funding/regional-tariff-response-initiative/rtri-who-can-apply.html"),
 "p9_mega": ("Department of Finance Canada: Productivity Mega Deduction announcement (September 2026)", "https://www.canada.ca/en/department-finance/news/2026/09/government-of-canada-introduces-new-productivity-mega-deduction-to-boost-canadas-advantage-as-the-most-competitive-g7-country-for-new-business-inve.html"),
 "p9_super": ("Segal GCSE: Manufacturing and processing tax incentives (2026, on Bill C-15)", "https://segalgcse.com/insights/tax-pulse/manufacturing-and-processing-tax-incentives/"),
 "p9_bill": ("Department of Finance Canada: legislation to implement Budget 2026 introduced (November 26, 2026)", "https://www.canada.ca/en/department-finance/news/2026/11/minister-champagne-introduces-legislation-to-implement-budget-2026-masters-of-our-destiny.html"),
 "p9_c43": ("Parliament of Canada, LEGISinfo: Bill C-43, Budget 2026 Implementation Act, No. 1 (status read December 2026)", "https://www.parl.ca/legisinfo/en/bill/45-1/c-43"),
}
META = dict(desc="What a robot that learns really costs, when to buy, lease or wait, and a 90-day pilot with number gates, worked through for a 45-person shop.",
            cats=["artificial-intelligence", "operational-efficiency"],
            tags=["Physical AI", "Robotics", "Automation cost", "Payback", "Robots as a service", "Pilot project", "Manufacturing", "SMEs"],
            related=[3, 8, 7], journal=["j3"])

FX, WAGE, H2, H1, JOB = 1.44, M.SHOP["wage"], M.HOURS, M.HOURS // 2, 1900   # JOB: loose castings, as scored in Part 4
BASE, POOR = (0.90, 0.10), (0.70, 0.30)                       # availability, intervention share
# line, what it covers, published US$ range (k) or note, programmed cell, AI-driven cell
LINES = [
 ("Robot (published range: cobot arm only)", (25, 75), 65000, 90000),
 ("Grippers and tooling", "Custom tooling and controls can add 25% to 100%", 20000, 35000),
 ("Added vision", (10, 30), 0, 25000),
 ("Cell, guarding, power and air", (10, 50), 30000, 40000),
 ("Integration and programming", "Can double the robot cost", 45000, 55000),
 ("Training data and set-up", None, 0, 45000),
 ("Risk assessment, commissioning, operator training", "Courses only: US$2,000 to US$5,000", 20000, 30000),
]
YEARLY = [("support and spares", 8000, 11000), ("software", 2000, 17000), ("new parts, retraining and retesting", 5000, 12000)]
INV = [sum(r[i] for r in LINES) for i in (2, 3)]
RUN = [sum(r[i] for r in YEARLY) for i in (1, 2)]
FEE, OWN = 7200, 6000                                         # lease: monthly fee; the shop's own yearly cost
CH = {"prog": dict(name="Programmed cobot cell", invest=INV[0], run=RUN[0], fee=0),
      "ai": dict(name="AI-driven cell", invest=INV[1], run=RUN[1], fee=0),
      "lease": dict(name="Leased service", invest=0, run=OWN, fee=FEE)}

def B(k, h=H2, r=BASE): c = CH[k]; return M.net(h, r[0], WAGE, r[1], c["run"] + 12 * c["fee"])
def PB(k, h=H2, r=BASE): c = CH[k]; return M.payback(c["invest"], h, r[0], WAGE, r[1], c["run"] + 12 * c["fee"])
def money(x): return ("&minus;" if x < 0 else "") + f"CA${abs(round(x)):,}"
def yrs(x): return "Never" if x is None else f"{x:.1f} years"
def cell(k, h, r):
    return f"{money(B(k, h, r) / 12)} a month" if k == "lease" else yrs(PB(k, h, r))
def cad(lo, hi): return f"US${lo},000 to US${hi},000 (CA${round(lo*FX):,},000 to CA${round(hi*FX):,},000)"

# pilot gates: day, availability, intervention share
GATES = [(30, 0.60, 0.30), (60, 0.75, 0.20), (90, 0.85, 0.10)]
CEIL = 4                                                      # the example owner's longest acceptable payback, years
NEED, FAILS, PMAX, CPH, LASTDAYS = 850, 3, 0.01, 15, 21                          # damaged-part target; cycles per running hour; working days in days 61-90
RUNH = NEED / CPH; SCHED = RUNH / GATES[2][1]
DAYH = JOB / M.SHOP["days"]; CAN = LASTDAYS * DAYH * GATES[2][1] * CPH
NEEDH = (INV[1] / CEIL + RUN[1]) / (WAGE * GATES[2][1] * (1 - GATES[2][2]))   # hours for the payback limit at gate 3


def calc():
    sl = lambda i, lab, lo, hi, st, v, o: (f'<div class="oee-sl" id="ph9-w-{i}"><label for="ph9-{i}">{lab} <output id="ph9-{i}-o" for="ph9-{i}">{o}</output></label>'
                                           f'<input type="range" id="ph9-{i}" min="{lo}" max="{hi}" step="{st}" value="{v}"></div>')
    btn = lambda g, v, t, on: f'<button type="button" class="ph9-btn" data-g="{g}" data-v="{v}" aria-pressed="{"true" if on else "false"}">{t}</button>'
    cfg = html.escape(json.dumps(dict(choices=CH, base=BASE, poor=POOR, ceil=CEIL)), quote=True)
    c = CH["ai"]; b = B("ai", JOB); cum = 7 * b - c["invest"]
    return f"""<figure class="ph-fig ph9" id="ph9"><div class="oee-calc" data-cfg="{cfg}">
<h3>Payback calculator</h3>
<p class="oee-hint">Pick a choice, the hours and a reliability case, then move any slider.</p>
<div class="ph9-sets">
<div class="ph9-set is-wide" role="group" aria-label="Choice"><span>Choice</span>{btn("c","prog","Programmed cell",0)}{btn("c","ai","AI-driven cell",1)}{btn("c","lease","Leased service",0)}</div>
<div class="ph9-set is-wide" role="group" aria-label="Hours a year"><span>Hours a year</span>{btn("s",JOB,f"Castings job, {JOB:,}",1)}{btn("s",H1,f"One full shift, {H1:,}",0)}{btn("s",H2,f"Two full shifts, {H2:,}",0)}</div>
<div class="ph9-set" role="group" aria-label="Reliability"><span>Reliability</span>{btn("r","base","Base case",1)}{btn("r","poor","Poor",0)}</div>
</div>
<div class="oee-sliders">
{sl("inv","Investment",20000,800000,5000,c["invest"],money(c["invest"]))}
{sl("fee","Monthly fee",1000,20000,100,FEE,money(FEE))}
{sl("h","Suitable hours a year",500,6000,100,JOB,f"{JOB:,} h")}
{sl("w","Labour cost an hour",20,80,1,int(WAGE),f"CA${WAGE:.0f}")}
{sl("a","Availability",30,99,1,90,"90%")}
{sl("f","Intervention share",0,80,1,10,"10%")}
{sl("m","Yearly running cost",0,150000,1000,c["run"],money(c["run"]))}
</div>
<div class="oee-tiles">
<div class="oee-tile"><span class="k">Labour hours freed</span><span class="v" id="ph9-hrs">{JOB*.81:,.0f}</span><span class="n">a year, after help given</span></div>
<div class="oee-tile"><span class="k">Net benefit a year</span><span class="v" id="ph9-net">{money(b)}</span><span class="n" id="ph9-netn">after running cost</span></div>
<div class="oee-tile key"><span class="k" id="ph9-pbk">Simple payback</span><span class="v" id="ph9-pb">{yrs(PB("ai", JOB))}</span><span class="n" id="ph9-pbn">investment &divide; net benefit</span></div>
<div class="oee-tile"><span class="k">Cash after 7 years</span><span class="v" id="ph9-cum">{money(cum)}</span><span class="n">before tax and financing</span></div>
</div>
<div class="ph9-chart" id="ph9-chart"></div>
<p class="ph9-say" id="ph9-say" aria-live="polite"></p>
</div><figcaption>Figure 1. Payback and cumulative cash over seven years. The buttons load the Table&nbsp;2 cases.</figcaption></figure>"""


def timeline():
    W, w, g, x0 = 760, 160, 36, 6
    xs = [x0 + i * (w + g) for i in range(4)]; yp, hp, yg, hg, yb, hb = 34, 112, 182, 132, 350, 52
    head = [("Before day 0", ["Baseline measured", "Risk assessment done", "Contract and exit agreed", "Operators named"]),
            ("Days 1 to 30", ["Install inside guarding", "Test every safety stop", "One casting family", "Attended, check all parts"]),
            ("Days 31 to 60", ["Castings plus 1 other job", "Log each stop and cause", "Operators clear faults", "Freeze the model"]),
            ("Days 61 to 90", ["Normal production", "No vendor on the floor", "Count cycles", "Run your own payback"])]
    pc = lambda x: f"{x*100:.0f}%"
    gate = [("Gate 0", ["4 weeks of baseline", "Signed risk assessment", f"{round(NEEDH,-2):,.0f} work hours listed", "If not, do not start"])] + [
        (f"Gate {i}, day {d}", [f"Availability {pc(a)}+", f"Intervention {pc(f)} or less", *q]) for i, (d, a, f), q in
        zip((1, 2, 3), GATES, (["All safety stops pass", "0 safety breaches"], ["Quality at baseline", "0 safety breaches", "Part 3 stages 2 to 4 pass"], [f"{FAILS} failures or fewer in {NEED}", "0 safety breaches", "4 of 5 operators say yes"]))]
    def head_r(x, y, c=P.NAVY): return f'<path d="M{x-10},{y-5} L{x},{y} L{x-10},{y+5} z" fill="{c}"/>'
    def head_d(x, y, c=P.NAVY): return f'<path d="M{x-5},{y-10} L{x},{y} L{x+5},{y-10} z" fill="{c}"/>'
    ln = lambda d, c=P.NAVY: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="1.6"/>'
    s = ""
    def card(x, y, h, t, ls, fill, st):
        r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{st}" stroke-width="1.4"/>' + P.txt(x + 10, y + 22, t, bold=True, fs=14)
        return r + "".join(P.txt(x + 10, y + 43 + 19 * i, l, fs=12) for i, l in enumerate(ls))
    s += P.txt(x0, 20, "What you do", fill=P.MUTED, bold=True)
    for i, x in enumerate(xs):
        m = x + w / 2
        s += card(x, yp, hp, *head[i], P.PALE, P.BLUE) + ln(f"M{m},{yp+hp} V{yg-10}") + head_d(m, yg)
        s += card(x, yg, hg, *gate[i], P.GREENF, P.GREEND)
        if i < 3:
            mx, y1, y2 = x + w + 12, yg + hg / 2, yp + hp / 2
            s += ln(f"M{x+w},{y1} H{mx} V{y2} H{xs[i+1]-10}") + head_r(xs[i+1], y2)
        s += ln(f"M{m},{yg+hg} V{yb-10}") + head_d(m, yb)
    s += P.box(xs[0], yb, 3 * w + 2 * g, hb, ["Gate missed: fix the cause and repeat that stage once.", "Missed twice: stop, return the equipment, keep the data."], fill=P.ORANGEF, stroke=P.ORANGE, fs=13)
    s += P.box(xs[3], yb, w, hb, ["Decide: buy, lease,", "or walk away"], fill=P.NAVY, stroke=P.NAVY, tc="#fff", fs=13)
    return P.svg("Timeline of the 90-day pilot. Preparation before day 0, then three stages of 30 days, each ending in a gate with numbers. A missed gate is fixed and repeated once or the pilot stops. Day 90 ends in a decision to buy, lease or walk away.", W, yb + hb + 8, s, minw=720)


def body():
    li = "".join(f'<tr><td>{n}</td><td>{cad(*r) if isinstance(r, tuple) else (r or "None found")}</td><td class="num">{p:,}</td><td class="num">{a:,}</td></tr>' for n, r, p, a in LINES)
    li += f'<tr class="oee-total"><td>Investment</td><td></td><td class="num">{INV[0]:,}</td><td class="num">{INV[1]:,}</td></tr>'
    li += f'<tr><td>Yearly running cost</td><td>Support alone: 10% to 15% of robot price</td><td class="num">{RUN[0]:,}</td><td class="num">{RUN[1]:,}</td></tr>'
    res = "".join(f'<tr><td>{c["name"]}{" (castings only if packed in layers)" if k == "prog" else ""}</td>' + "".join(f'<td class="num">{cell(k, h, r)}</td>' for h in (JOB, H2) for r in (BASE, POOR)) + "</tr>" for k, c in CH.items())
    gt = "".join(f'<tr><td class="nw">Day {d}</td><td class="num">{a*100:.0f}%</td><td class="num">{f*100:.0f}%</td><td class="num">{yrs(PB("ai", JOB, (a, f)))}</td><td class="num">{yrs(PB("ai", H2, (a, f)))}</td></tr>' for d, a, f in GATES)
    one = PB("ai", H2, (0.70, 0.10)); two = PB("ai", H2, (0.90, 0.30)); assert abs(one - two) < 1e-9
    per = BASE[0] * (1 - BASE[1]) * WAGE                       # value of one scheduled hour, base case
    fee_h = 23 * FX; lease_be = (12 * FEE + OWN) / per
    share = [LINES[0][i] / INV[i - 2] for i in (2, 3)]
    return f"""{P.CSS}<link rel="stylesheet" href="../assets/css/phys9.css">
<p>The example shop&rsquo;s best candidate for a robot that learns is picking loose castings from a bin into a machining centre, about {JOB:,} hours of work a year ({P.link(4)} scored it first). On that job alone, an AI-driven cell that runs well pays back in {yrs(PB("ai", JOB))}. Keep the same cell busy for two full shifts and it pays back in {yrs(PB("ai"))}. Let it run poorly on the castings and it never does.</p>
<p>So the price on the quote is only part of the answer. This article helps you choose to buy, lease or wait, and run a pilot that ends in a decision on day 90. The example shop is a 45-person metal fabricator in Vancouver, with {H2:,} scheduled hours a year on two shifts and labour at CA${WAGE:.0f} an hour all-in.</p>
<p>One thing comes before any quote. As Part&nbsp;4 advises, the shop should first ask the foundry to pack the castings in layers. If it agrees, an ordinary programmed cell may do the job.</p>

<h2>Price the project, then the robot</h2>
<p>The robot is the smaller part of the bill. One investor&rsquo;s essay says the arm is often only 25% to 50% of the project{P.cite("p9_cru")}; in our two example budgets it is {share[0]*100:.0f}% and {share[1]*100:.0f}%. Ask every bidder to fill in each line of Table&nbsp;1.</p>
{P.cap(1, "What the whole project costs. Published ranges in US dollars, converted at CA$1.44; the last two columns are our illustrative budgets in Canadian dollars.")}
<table><thead><tr><th>Line</th><th>Published range</th><th class="num">Programmed cell</th><th class="num">AI-driven cell</th></tr></thead><tbody>{li}</tbody></table>
<p>The published ranges come from one robot maker&rsquo;s 2026 guide{P.cite("p9_sb")}, converted at the Bank of Canada rate of December 21, 2026, rounded{P.cite("p9_boc")}. It sells robots, so read them as a seller&rsquo;s view. The same guide gives US$40,000 to US$150,000 (CA${40*FX:.0f},000 to CA${150*FX:.0f},000) for a complete collaborative robot, or cobot, system. A torch maker&rsquo;s March 2025 guide is close: US$52,000 to more than US$150,000 for cobot welding{P.cite("p9_binzel")}.</p>
<p>We found no published all-in price for an AI-driven tending cell. The robot maker&rsquo;s guide says AI features add 20% to 40% to the price{P.cite("p9_sb")}. Our budget goes higher because someone must also collect demonstrations of your parts, retrain and retest. Those lines are our assumptions; replace them with quotes.</p>
<p>There is a middle choice. If a vision-guided cell, where a camera finds the part and a written routine does the rest, can pick your castings, the training line may fall away. Taking CA${LINES[5][3]:,} off this budget still leaves {yrs(M.payback(INV[1] - LINES[5][3], JOB, .9, WAGE, .1, RUN[1]))} on the castings alone.</p>

<h2>Work out the payback</h2>
<p class="oee-formula">Net benefit = hours &times; availability &times; labour cost &times; (1 &minus; intervention share) &minus; running cost</p>
<p>Payback is the investment divided by that yearly net benefit. <em>Availability</em> is the share of scheduled hours the cell is able to run. <em>Intervention share</em> is the share of a person&rsquo;s time spent helping while it runs, so supervision is counted there. The base case uses 90% and 10%; the poor case uses 70% and 30%. {P.journal("j3", "The journal paper behind this model")} derives it, with a separate example in US dollars.</p>
{P.cap(2, "Simple payback for the example shop, or monthly net for the lease. Castings job at 1,900 hours a year, against two full shifts at 4,000. Canadian dollars.")}
<table><thead><tr><th>Choice</th><th class="num">Castings, base</th><th class="num">Castings, poor</th><th class="num">Two shifts, base</th><th class="num">Two shifts, poor</th></tr></thead><tbody>{res}</tbody></table>
{calc()}
<p><strong>Hours matter most.</strong> The running cost does not shrink when the cell stands idle. One full shift of {H1:,} hours still means {yrs(PB("ai", H1))} for the AI-driven cell. To reach four years at the day-90 gate levels below, it needs about {round(NEEDH, -2):,.0f} hours a year, so the castings would need another {round(NEEDH - JOB, -2):,.0f} hours of suitable work beside them.</p>
<p><strong>Reliability is money.</strong> On two full shifts, availability falling to 70% moves payback from {yrs(PB("ai"))} to {yrs(one)}. Intervention rising to 30% does exactly the same. Both together give {yrs(PB("ai", H2, POOR))}.</p>
<p><strong>The programmed cell wins if parts arrive in order.</strong> With layered castings it pays back in {yrs(PB("prog", JOB))}.</p>
<p>Simple payback ignores tax, financing and ramp-up. It assumes your operator&rsquo;s pace; if the cell runs at 80% of that, cut the hours by 20%. And freed hours become cash only when they replace overtime, avoid a hire or make parts you can sell.</p>

<h2>Leasing: read the fee against the hour</h2>
{P.key()}
<p>With robots as a service, you pay a fee and the supplier keeps the machine and most of the repair risk. We found few published fees. An August 2025 New York Times report gave two for stacking boxes: about US$23 an hour for a robot rented to a food plant {P.ev("production", "independent")}, and about US$4,950 a month for a leased palletizer{P.cite("p9_rent")}. Both are simpler jobs than tending mixed parts. So read the lease row as a best case: it leaves out guarding, integration and training on your parts, which a supplier may charge separately.</p>
<p>The monthly figure converts to about CA${4950*FX:,.0f}, so we used CA${FEE:,} plus CA${OWN:,} a year of the shop&rsquo;s own costs. On two full shifts the lease leaves {money(B("lease")/12)} a month. On the castings alone it loses {money(-B("lease", JOB)/12)} a month. It needs about {round(lease_be, -2):,.0f} scheduled hours a year to break even, in the base case.</p>
<p>The hourly figure converts to CA${fee_h:.2f}. In the base case, one scheduled hour is worth CA${per:.2f} to the shop. Billed on every scheduled hour, the fee takes all of the benefit. What a lease does buy is the right to stop.</p>

<h2>Buy, lease or wait</h2>
<ul>
<li><strong>Buy</strong> when the base case pays back within your limit, the poor case still pays back within seven years, the life we assume here, and the supplier can show you the same job running at a customer. A programmed cell on two full shifts passes: {yrs(PB("prog"))} and {yrs(PB("prog", H2, POOR))}. On layered castings alone it misses: {yrs(PB("prog", JOB))} is fine, {yrs(PB("prog", JOB, POOR))} is not. Prove its reliability first.</li>
<li><strong>Lease, or pay for a pilot,</strong> when the base case works and the poor case does not. That is the AI-driven cell, if you can fill two shifts.</li>
<li><strong>Wait</strong> when the hours are not there, when nobody can own the cell, when the process feeding it is unstable, or when the supplier will not put availability and intervention in writing. That is the AI-driven cell on the castings alone.</li>
</ul>
<p>Waiting is common. In 2022, 21.4% of Canadian firms that had adopted robots rated low return or long payback a high obstacle{P.cite("statcan")}.</p>

<h2>Funding that may apply</h2>
<p>Run the numbers without funding first. Then check these, and speak to the program before you sign anything.</p>
<ul>
<li><strong>NRC IRAP</strong> may support incorporated, for-profit firms with up to 500 full-time-equivalent staff that develop innovative, technology-driven products or services. It does not fund purely commercial activity{P.cite("p9_irap")}, so buying a standard cell is unlikely to fit.</li>
<li><strong>SR&amp;ED</strong> may cover the work of resolving a real technological uncertainty, not the installation of a robot that already works. The CRA offers optional pre-claim approval{P.cite("p9_cra")}. See <a href="sred-for-engineering-and-software-projects-what-changed-in-2026.html">our SR&amp;ED article</a>.</li>
<li><strong>Regional agencies.</strong> In British Columbia, PacifiCan&rsquo;s tariff response program lists automation among its examples. It is for B.C. firms of 10 to 499 full-time staff, operating since at least March 2022, that send at least 25% of sales to the U.S. or China or are hurt by trade disruption. Other conditions apply. It was accepting applications when we checked{P.cite("p9_rtri")}. Other regions have their own agencies.</li>
<li><strong>Faster write-off.</strong> Eligible manufacturing machinery may already be written off in full in its first year of use, under rules enacted in March 2026{P.cite("p9_super")}. The proposed Productivity Mega Deduction would extend that to most equipment acquired on or after September 15, 2026, and make it permanent{P.cite("p9_mega")}. Bill C-43, tabled on November 26, 2026, would enact it{P.cite("p9_bill")}; it was in a House committee when we checked{P.cite("p9_c43")}. Both change when you deduct, not how much. Ask your accountant which applies.</li>
</ul>
<p>Our <a href="../funding.html">funding finder</a> lists more programs. Ask your accountant how a lease is treated.</p>

<h2>The 90-day pilot</h2>
<p>A pilot replaces the assumptions in Table&nbsp;2 with your own measurements. The example shop would run it on the loose castings, and only if two things are true: the foundry cannot pack in layers, and the shop has listed enough other work to fill about {round(NEEDH, -2):,.0f} hours a year. Write the gates into the contract.</p>
<p>We found no published price for a pilot. In our budget, the lines you could not send back (cell, integration, training and commissioning) come to CA${sum(LINES[i][3] for i in (3, 4, 5, 6)):,} of the CA${INV[1]:,}. Settle who carries them before day 0.</p>
{P.fig(timeline(), 2, "The 90-day pilot. Each stage ends at a gate with numbers, and the last gate ends in a decision.")}
<p><strong>Before day 0.</strong> Measure the job as it runs now, for four weeks: good parts an hour, scrap, stops and labour hours. Nothing runs near people until the risk assessment for this layout is finished and its measures are in place. Name CSA Z434:26 in the contract and ask your provincial regulator which edition it accepts ({P.link(8)}).</p>
<p><strong>The gates.</strong> The example owner&rsquo;s limit is a {CEIL}-year payback. Table&nbsp;3 shows that the first two gates only permit you to continue, and that passing the last one still does not justify buying for the castings alone. Use the average of each stage&rsquo;s last two weeks, never the best day.</p>
{P.cap(3, "The gate numbers, and the AI-driven cell's payback if it stayed at that level.")}
<table><thead><tr><th>Gate</th><th class="num">Availability, at least</th><th class="num">Intervention, at most</th><th class="num">Payback, castings only</th><th class="num">Payback, two full shifts</th></tr></thead><tbody>{gt}</tbody></table>
<p><strong>The other work.</strong> The purchase rests on hours beyond the castings, so days 31 to 60 add one job from that list. Count those hours at day 90 only if the cell has run them at these levels.</p>
<p><strong>Quality.</strong> Run stages 2 to 4 of the site acceptance test in {P.link(3)} by day 60. Day 90 uses its long run, with the same definition of a failed cycle: at most {FAILS} failed cycles in {NEED}, which supports a failure rate of {PMAX*100:.0f}% or less with 95% confidence. Add one rule: none of those failures may damage a casting or the machine. By the rule of three, {NEED} cycles without damage support a damage rate below about one in {round(NEED/3, -1):.0f}. At {CPH} cycles a running hour and {GATES[2][1]*100:.0f}% availability, the castings need {SCHED:.0f} scheduled hours, or about {SCHED/DAYH:.0f} working days, and the stage has {LASTDAYS}. If the model or the gripper changes, start the count again.</p>
<p><strong>Recovery.</strong> Your own people must restart the cell within 30 minutes without the supplier. That limit and the 10% intervention share are this series&rsquo; starting points, not published limits. So are the availability figures.</p>
<p><strong>Safety.</strong> The limit is zero: nobody inside the guarded area while it can move, and no safety stop that fails or is bypassed. A clean 90 days does not prove the cell safe, because no short trial can.</p>
<p><strong>People.</strong> Ask the five operators who ran it, in writing, whether they would keep it. Four yeses pass.</p>
<p><strong>Who does what.</strong> The owner sets the payback limit and chairs each gate. The production lead owns the pilot and the log. Operators clear faults and record causes. Maintenance and the safety committee check guarding and stops. The vendor trains, tunes and, after day 60, leaves the floor.</p>
<p>Ninety days can be short. Toyota Motor Manufacturing Canada spent a year on testing and an on-site pilot {P.ev("pilot", "user")} before signing a robots-as-a-service agreement{P.cite("tmmc", "tmmcams")}. Extend once at most, with the same gates.</p>

<h2>Terms to ask for before you sign</h2>
{P.cap(4, "Contract terms to negotiate for the pilot and the first year.")}
<table><thead><tr><th>Term</th><th>Ask for</th></tr></thead><tbody>
<tr><td>Exit</td><td>Walk away at any missed gate for a fixed, stated cost, with removal included</td></tr>
<tr><td>Acceptance</td><td>Final payment tied to the day-90 gates, measured from raw logs you can read</td></tr>
<tr><td>Data ownership</td><td>You own video, demonstrations and logs from your site; your written consent before they train anything for others</td></tr>
<tr><td>Support response</td><td>Remote help within one hour on both shifts; on site by the next working day</td></tr>
<tr><td>Model updates</td><td>Ten working days&rsquo; written notice, your right to refuse or roll back, and a repeat of stages 2 to 4 of the acceptance test</td></tr>
<tr><td>Continuity</td><td>What still works if the link drops, the subscription ends or the supplier closes</td></tr>
</tbody></table>

<h2>What to do this month</h2>
<ol>
<li>Choose one job and count the hours a year it really has.</li>
<li>Start the baseline.</li>
<li>Put your numbers in Figure&nbsp;1. Try the poor case first.</li>
<li>Send Table&nbsp;1 to two suppliers, one offering a programmed cell and one an AI-driven cell.</li>
<li>Write down your payback limit and the three gates, and have the owner sign them.</li>
</ol>
{P.takeaway("Decide on hours, availability and intervention, then on price. If parts can arrive in order, start with a programmed cell. If they cannot, and you can fill close to two shifts, pay for a 90-day pilot with a way out. If you cannot fill the hours, wait.")}
{P.series_list(9)}
@@SOURCES@@
{P.NOTE}
<script src="../assets/js/phys9.js" defer></script>"""


if __name__ == "__main__":
    for k in CH:
        for r in (BASE, POOR):
            for h in (JOB, H1, H2): print(k, r, h, round(B(k, h, r)), PB(k, h, r))
