"""CFD series, Part 6: buy, outsource or build. What CFD costs a small company (V5.88).

Numbers come from content/cfd/part6/model.py (results.json); the calculator (assets/js/cfd6.js) runs the same model.
Prices were researched on the web in November 2026; each one is listed with its source in SRC below.

Usage:  python3 -I content/cfd/part6/model.py
        python3 content/articles/cfd_part6_article.py
"""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sizing_articles import svg, fig, txt, CSS, NAVY, BLUE, GREEN, GREEND, ORANGE, MUTED, LINE, PALE, eq, im, mathjs, f0, nowrap

DATE = "2026-11-29"
SLUG = "buy-outsource-or-build-what-cfd-costs-a-small-company"
SER = {"name": "CFD series", "part": 6, "of": 6}
P = ["what-cfd-is-and-when-it-is-worth-paying-for", "how-to-read-a-cfd-result-contours-vectors-and-streamlines",
     "the-cfd-mesh-why-the-same-problem-gives-different-answers", "turbulence-models-in-plain-language",
     "can-you-trust-cfd-checking-it-against-hand-calculations", SLUG]
PL = lambda n, t=None: f'<a href="{P[n - 1]}.html">{t or "Part&nbsp;" + str(n)}</a>'

R = json.load(open(os.path.join(HERE, "..", "cfd", "part6", "results.json"), encoding="utf-8"))
D, CX = R["defaults"], R["cx"]
PR = R["presets"]
pl, mk, tp = PR["plant"], PR["maker"], PR["twophase"]
BE = R["breakeven_by_cx"]
ROUTES = [("buy", "Buy a licence", "#1F5F8B"), ("cloud", "Cloud CFD", "#7A5AA6"), ("out", "Outsource", "#C76A1E"),
          ("build", "Build (open source)", "#2E8B57"), ("test", "Physical tests only", "#8A8F98")]


def money(x):
    a = abs(x)
    if a >= 1e6: return f"${a / 1e6:.2f}M"
    if a >= 1e4: return f"${a / 1e3:,.0f}K"
    return f"${a:,.0f}"


def usd(x): return f"US${x:,.0f}"


# Sources (checked November 2026). Numbers used in the article and the calculator.
SRC = {
    "pricer": ("ThePricer, &ldquo;How much does an ANSYS license cost?&rdquo;, updated November 21, 2026 (quotes a reseller benchmark from Ozen Engineering, March 2024, and WorQuick, January 2025)", "https://www.thepricer.org/ansys-cost/"),
    "star": ("Resolved Analytics, &ldquo;STAR-CCM+ Power Session license&rdquo; (Siemens reseller page)", "https://resolved-analytics.squarespace.com/starccm/starccm-power-session-license-pricing"),
    "comsol": ("Humusoft (COMSOL reseller), &ldquo;COMSOL Multiphysics licensing&rdquo;", "https://humusoft.cz/en/comsol/licensing/"),
    "adskcdw": ("CDW, &ldquo;Autodesk CFD Ultimate 2027 New Subscription, Annual, 1 seat&rdquo;", "https://www.cdw.com/product/autodesk-cfd-ultimate-2027-new-subscription-annual-1-seat/9115998"),
    "sw": ("Hawk Ridge Systems, &ldquo;SOLIDWORKS Flow Simulation&rdquo; (online store, US)", "https://hawkridgesys.com/product/solidworks-flow-simulation"),
    "adsk": ("Autodesk, &ldquo;What&rsquo;s new in Autodesk CFD 2027&rdquo;", "https://help.autodesk.com/cloudhelp/2027/ENU/SimCFD-WhatsNew/files/WHATS_NEW_2027.htm"),
    "simscale": ("SimScale, &ldquo;Pricing&rdquo;", "https://www.simscale.com/product/pricing/"),
    "aws": ("CFD Direct, &ldquo;Pay-as-you-go computing&rdquo; (OpenFOAM on AWS)", "https://cfd.direct/cloud/aws/pricing/"),
    "train": ("CFD Direct, &ldquo;OpenFOAM training: pricing and booking&rdquo;", "https://cfd.direct/openfoam-training/europe"),
    "cadcrowd": ("Cad Crowd, &ldquo;What are CFD engineering rates, consulting services costs and company pricing?&rdquo;, published October 12, 2022, updated February 10, 2023", "https://www.cadcrowd.com/blog/?p=24579"),
    "ssblog": ("SimScale, &ldquo;CFD consulting vs in-house&rdquo;, updated September 21, 2026", "https://www.simscale.com/blog/cfd-consulting-vs-in-house/"),
    "ey": ("EY Tax News, &ldquo;Canada&rsquo;s 2025 Budget Implementation Bill No. 1 receives Royal Assent&rdquo;, March 30, 2026", "https://taxnews.ey.com/news/2026-0752-canadas-2025-budget-implementation-bill-no-1-receives-royal-assent"),
    "pwc26": ("PwC Canada, &ldquo;2026 Federal Budget analysis: Innovation and simplification&rdquo; (Budget tabled November 5, 2026)", "https://www.pwc.com/ca/en/services/tax/budgets/2026/2026-federal-budget-analysis.html"),
    "irap": ("National Research Council Canada, &ldquo;Financial support for technology innovation&rdquo; (NRC IRAP)", "https://nrc.canada.ca/en/support-technology-innovation/financial-support-technology-innovation"),
}
ORDER = list(SRC)
def cite(k): return f"@@CITE:{k}@@"   # numbered in order of first use by number_cites()


def number_cites(body):
    order = []
    for k in re.findall(r"@@CITE:(\w+)@@", body):
        if k not in order: order.append(k)
    order += [k for k in ORDER if k not in order]
    body = re.sub(r"@@CITE:(\w+)@@", lambda m: f'<sup><a href="#cfd6-s{order.index(m.group(1)) + 1}">[{order.index(m.group(1)) + 1}]</a></sup>', body)
    srcs = "".join(f'<li id="cfd6-s{i + 1}">{SRC[k][0]}. <a href="{SRC[k][1]}" rel="noopener">{html.escape(SRC[k][1])}</a></li>' for i, k in enumerate(order))
    return body.replace("@@SOURCES@@", srcs)


def fig_curve(narrow=False):
    """Three-year cost against studies a year for the typical study, all five routes, with the crossovers.
    narrow=True draws the small-screen version: larger type, fewer ticks, legend in two columns under the plot."""
    cur = pl["curve"]; ns = cur["n"]; N = ns[-1]
    if narrow:
        x0, y0, w, h, fs, yt, xt, cols, colw, rowh = 62, 34, 280, 230, 15, 300000, 12, 2, 170, 26
    else:
        x0, y0, w, h, fs, yt, xt, cols, colw, rowh = 96, 44, 580, 250, 12.5, 100000, 6, 3, 190, 24
    ymax = 600000
    X = lambda n: x0 + n / N * w
    Y = lambda v: y0 + h - min(v, ymax * 1.04) / ymax * h
    s = ""
    for v in range(0, ymax + 1, yt):
        yy = Y(v)
        s += f'<line x1="{x0}" y1="{yy:.1f}" x2="{x0 + w}" y2="{yy:.1f}" stroke="{LINE}"/>' + txt(x0 - 8, yy + 5, money(v) if v else "$0", "end", MUTED, fs - 0.5)
    for n in range(0, N + 1, xt):
        s += txt(X(n), y0 + h + fs + 6, str(n), "middle", MUTED, fs - 0.5)
    xl = "Typical studies a year" if narrow else "Typical studies a year (3D, steady, one geometry and a few variants)"
    s += txt(x0 + w / 2, y0 + h + 2 * fs + 14, xl, "middle", NAVY, fs, True)
    s += txt(4 if narrow else 14, fs + 4, "Three-year cost, US dollars", fill=NAVY, fs=fs, bold=True)
    cid = "cfd6cn" if narrow else "cfd6c"
    s += f'<defs><clipPath id="{cid}"><rect x="{x0}" y="{y0 - 2}" width="{w}" height="{h + 4}"/></clipPath></defs><g clip-path="url(#{cid})">'
    for k, name, col in ROUTES:
        pts = " ".join(f"{X(n):.1f},{Y(v):.1f}" for n, v in zip(ns, cur["routes"][k]))
        dash = ' stroke-dasharray="6 5"' if k == "test" else ""
        s += f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{3 if narrow else 2.5}"{dash}/>'
    s += "</g>"
    # crossover markers: where cloud CFD and a bought licence first cost no more than outsourcing
    for k in ("cloud", "buy"):
        n = pl["breakeven"][k]; v = cur["routes"]["out"][n]
        s += f'<circle cx="{X(n):.1f}" cy="{Y(v):.1f}" r="{5.5 if narrow else 4.5}" fill="#fff" stroke="{NAVY}" stroke-width="2"/>'
    # legend under the plot
    short = {"Build (open source)": "Open source", "Physical tests only": "Tests only"}
    items = [(k, short.get(name, name) if narrow else name, col) for k, name, col in ROUTES]
    items.append(("dot", "Break-even" if narrow else "Break-even with outsourcing", None))
    ly0 = y0 + h + 2 * fs + 40
    for i, (k, name, col) in enumerate(items):
        lx = (4 if narrow else x0) + (i % cols) * colw; ly = ly0 + (i // cols) * rowh
        if k == "dot":
            s += f'<circle cx="{lx + 12}" cy="{ly}" r="5" fill="#fff" stroke="{NAVY}" stroke-width="2"/>'
        else:
            dash = ' stroke-dasharray="6 5"' if k == "test" else ""
            s += f'<line x1="{lx}" y1="{ly}" x2="{lx + 24}" y2="{ly}" stroke="{col}" stroke-width="3"{dash}/>'
        s += txt(lx + 30, ly + fs * 0.35, name, "start", NAVY, fs)
    H = ly0 + ((len(items) - 1) // cols) * rowh + 16
    W = (x0 + w + 16) if narrow else (x0 + w + 40)
    lab = (f"Line chart of three-year cost against the number of typical CFD studies a year, 0 to 24, for five routes. Outsourcing rises "
           f"steadily at {money(cur['routes']['out'][1])} per yearly study. Cloud CFD becomes cheaper than outsourcing from {pl['breakeven']['cloud']} studies a year, "
           f"buying a licence and building with open source from {pl['breakeven']['buy']} and {pl['breakeven']['build']}. Physical tests alone rise far faster than any CFD route.")
    return svg(lab, W, H, s, minw=0)


def fig_curve_both():
    """Wide figure above 560 px, narrow figure below; cfd6.css switches between them by viewport width."""
    return f'<div class="cfd6-f1w">{fig_curve()}</div><div class="cfd6-f1n">{fig_curve(True)}</div>'


def calc_box():
    model = {"defaults": D, "cx": CX, "years": R["years"],
             "presets": {k: {"inputs": v["inputs"], "note": v["note"]} for k, v in PR.items()}}
    data = html.escape(json.dumps(model, separators=(",", ":")), quote=True)
    opts = "".join(f'<option value="{k}">{html.escape(v["short"])}</option>' for k, v in CX.items())
    inp = lambda k, lab, unit, step, h="": (f'<label class="cfd6-f" for="cfd6-{k}"><span>{lab}</span><span class="cfd6-in">'
                                             f'<input type="number" id="cfd6-{k}" step="{step}" min="0" inputmode="decimal"><em>{unit}</em></span>'
                                             + (f"<small>{h}</small>" if h else "") + "</label>")
    tiles = "".join(f'<div class="oee-tile" id="cfd6-tile-{k}"><span class="k"><i style="background:{c}"></i>{n}</span>'
                    f'<span class="v" id="cfd6-t-{k}"></span><span class="n" id="cfd6-p-{k}"></span></div>' for k, n, c in ROUTES)
    return f"""<figure class="cfd6-fig">
<div class="oee-calc cfd6" id="cfd6-calc" role="group" aria-labelledby="cfd6h" data-model="{data}">
<h3 id="cfd6h">Try it: which route costs least?</h3>
<div class="cfd6-pre"><span>Start from:</span><button type="button" data-preset="plant" aria-pressed="true">One study a year</button><button type="button" data-preset="maker" aria-pressed="false">Monthly studies</button><button type="button" data-preset="twophase" aria-pressed="false">Two complex studies a year</button><span class="cfd6-track" aria-hidden="true"><span id="cfd6-bar"></span></span></div>
<p id="cfd6-note" aria-live="polite"></p>
<div class="cfd6-grid">
<fieldset><legend>Your work</legend>
<label class="cfd6-f" for="cfd6-nr"><span>Studies a year</span><span class="cfd6-in"><input type="range" id="cfd6-nr" min="0" max="24" step="1" aria-label="Studies a year, slider"><input type="number" id="cfd6-n" min="0" max="200" step="1" inputmode="numeric" aria-label="Studies a year"></span></label>
<label class="cfd6-f" for="cfd6-cx"><span>Complexity of a typical study</span><select id="cfd6-cx">{opts}</select><small id="cfd6-cxh"></small></label>
{inp("rate", "Staff cost of your engineer", "$ an hour", 1, "Assumed: salary plus benefits and overhead.")}
</fieldset>
<fieldset><legend>Prices (change them to your quotes)</legend>
{inp("licence", "Commercial licence", "$ a year", 1000, "Assumed; get a quote.")}
{inp("cloudSub", "Cloud CFD subscription", "$ a year", 1000, "Quote only; assumed.")}
{inp("coreHr", "Cloud compute", "$ a core-hour", 0.01, "About $0.10 on demand.")}
{inp("consult", "Consultant price per study", "$", 500, "Assumed; 2022&ndash;23 US range $2K to $20K.")}
{inp("hours", "Engineer hours per study, in house", "hours", 1, "Assumed; once trained.")}
{inp("test", "Physical test per study", "$", 1000, "A rig or water model; assumed.")}
</fieldset>
</div>
<div class="cfd6-chartbox"><canvas id="cfd6-chart" role="img" aria-label="Bar chart of the three-year cost of each route at the chosen number of studies, and a line chart of three-year cost against studies a year from 0 to 24. Both update as the inputs change."></canvas></div>
<div class="oee-tiles" aria-live="polite">{tiles}</div>
<p class="oee-hint" id="cfd6-be"></p>
<p class="oee-hint" id="cfd6-vs"></p>
</div>
<figcaption>Figure 2. The three-year cost model as a calculator. It tours three starting cases until you change an input. The green-edged tile is the cheapest CFD route. All prices are US dollars and can be replaced with your own quotes.</figcaption>
</figure>"""


def article():
    c = CX["typical"]
    r = lambda pr, k: pr["result"][k]["total"]
    cheapest = lambda pr: min(("buy", "cloud", "out", "build"), key=lambda k: pr["result"][k]["total"])
    NM = {"buy": "buying a licence", "cloud": "cloud CFD", "out": "outsourcing", "build": "building with open source"}
    price_rows = [
        ("Ansys Fluent or CFX (commercial licence)", "No published price for Fluent or CFX. A reseller benchmark puts a smaller Ansys package (any product) at US$10,000 to US$50,000 (March 2024); a perpetual Ansys Mechanical (structural, not CFD) licence starts near US$22,000 plus 18% to 20% a year for maintenance (January 2025). Ansys is now part of Synopsys (July 2025).", cite("pricer"), "Quote only"),
        ("Siemens Simcenter STAR-CCM+", "Quote only. The Power Session licence is a fixed yearly or multi-year price with no limit on cores.", cite("star"), "Quote only"),
        ("COMSOL with the CFD Module", "Quote only. Maintenance is 20% to 25% of the purchase price a year.", cite("comsol"), "Quote only"),
        ("SolidWorks Flow Simulation", "US$2,435 to US$8,118 for a 3-month or 1-year term, on top of a SolidWorks CAD licence.", cite("sw"), "Published"),
        ("Autodesk CFD", "Still sold: the 2027 release is current, so there is no successor yet. Sold by yearly subscription; a US reseller lists CFD Ultimate 2027 at about US$8,700 a year.", cite("adsk") + cite("adskcdw"), "Reseller price"),
        ("SimScale (cloud)", "Community plan free (2,000 core-hours, 10 simulations). Paid plans are quote only; Professional includes 10,000 core-hours.", cite("simscale"), "Free tier published"),
        ("Cloud compute (for OpenFOAM or any solver)", "About US$0.10 a core-hour on demand (Intel or AMD), about US$0.03 on spot capacity.", cite("aws"), "Published estimate"),
        ("OpenFOAM", "Free, open source (GPL). Free ParaView to view results.", "", "Free"),
        ("OpenFOAM training", "GBP 1,250 or EUR 1,450 a course of two to three days; two courses GBP 2,300 or EUR 2,600.", cite("train"), "Published"),
        ("CFD consultant", "US figures from 2022&ndash;23 (no current Canadian source found): US$1,500 to US$4,500 an analysis, or US$80 to US$120 an hour, at some US firms; about US$2,000 for a simple 2D study to about US$20,000 for a complex transient one. A SimScale article (2026) cites the European Gravitational Observatory paying tens of thousands of euros in consultancy fees on each cleanroom airflow project.", cite("cadcrowd") + cite("ssblog"), "Dated ranges"),
    ]
    prt = "".join(f'<tr><td>{a}</td><td>{b}{s}</td><td>{d}</td></tr>' for a, b, s, d in price_rows)
    asm = [
        ("Commercial licence, one seat", usd(D["licence"]) + " a year", "Assumption: no general-purpose CFD vendor publishes a yearly price. For scale, Ansys licences benchmark at US$10K to US$50K (not a yearly rate) and Autodesk CFD Ultimate 2027 lists at about US$8,700 a year"),
        ("Cloud CFD subscription", usd(D["cloudSub"]) + " a year", "Assumption: paid plans are quote only"),
        ("Cloud CFD learning", f'{f0(D["cloudLearn"])} hours, no paid course', "Assumption"),
        ("Workstation (buy and build routes)", usd(D["station"]) + " once", "Assumption: a 16 to 32-core desktop with 128 GB"),
        ("Vendor training (buy route)", usd(D["buyCourse"]) + f' plus {f0(D["buyLearn"])} hours', "Assumption"),
        ("Open-source training and learning", usd(D["osCourse"]) + f' plus {f0(D["osLearn"])} hours, and {f0(D["osSetup"])} hours to set up checked case templates', "Course price from " + cite("train") + ", converted; hours an assumption"),
        ("First-year slowdown", f'Studies take {D["buyYr1"]}× as long (licence), {D["cloudYr1"]}× (cloud), {D["osYr1"]}× (open source)', "Assumption (learning curve)"),
        ("Open source, steady state", f'{D["osFactor"]}× the hours of a commercial tool', "Assumption (more scripting, fewer wizards)"),
        ("Your engineer&rsquo;s review of a bought study", f'{f0(D["review"])} hours a study', "Assumption (scope, inputs, acceptance checks)"),
        ("Staff cost", f'US${f0(D["rate"])} an hour', "Assumption (salary plus overhead); change it in Figure 2"),
    ]
    asmt = "".join(f'<tr><td>{a}</td><td>{b}</td><td>{d}</td></tr>' for a, b, d in asm)
    cxt = "".join(f'<tr><td>{v["label"]}</td><td class="num">{f0(v["hours"])}</td><td class="num">{f0(v["core"])}</td><td class="num">{money(v["consult"])}</td><td class="num">{money(v["test"])}</td></tr>' for v in CX.values())
    res_rows = "".join(
        f'<tr><td>{n}</td><td class="num">{money(r(pl, k))}</td><td class="num">{money(r(mk, k))}</td><td class="num">{money(r(tp, k))}</td></tr>'
        for k, n, _ in ROUTES)
    be_rows = "".join(
        f'<tr><td>{CX[cx]["label"].split(" (")[0]}</td>' + "".join(
            f'<td class="num">{BE[cx][k] if BE[cx][k] else "Not within 60"}</td>' for k in ("cloud", "buy", "build")) + "</tr>" for cx in CX)
    tot_eq = eq(r"C_{3\,\mathrm{yr}} = F + N\,v\,\bigl(f_1 + 2\bigr)")
    body = f"""{CSS}
<link rel="stylesheet" href="../assets/css/cfd6.css">
<p>The first five parts of this series were about getting CFD right. {PL(1)} said what CFD is and when it pays. {PL(2)} showed how to read a result, {PL(3)} why the mesh changes the answer, {PL(4)} what turbulence models do, and {PL(5)} how to check CFD against hand calculations. This last part is about money. A small or mid-sized company that needs a flow answer has five ways to get it: buy a licence, rent CFD in the cloud, hire a consultant, build skills on free open-source software, or skip CFD and test.</p>
<p>The short answer: for one study a year, outsource. From about two a year, cloud CFD can win in this article&rsquo;s model, but only because of an assumed US$10,000 subscription; with a dearer quote, outsourcing stays cheapest longer. Bring CFD in house with a licence or open source only when you have steady work, an engineer who will stay with it, and the time to learn it properly. The licence is rarely the biggest cost. Your engineer&rsquo;s time is.</p>
<h2>Five ways to get a flow answer</h2>
<table>
<tr><th>Route</th><th>What you pay for</th><th>Who does the work</th></tr>
<tr><td>Buy a licence</td><td>Commercial software by the year, a workstation, training</td><td>Your engineer</td></tr>
<tr><td>Cloud CFD</td><td>A browser-based platform by subscription, plus computing time</td><td>Your engineer</td></tr>
<tr><td>Outsource</td><td>A price per study</td><td>A consultant; your engineer scopes and checks</td></tr>
<tr><td>Build with open source</td><td>A workstation, training and a lot of learning time; the software is free</td><td>Your engineer</td></tr>
<tr><td>Physical tests only</td><td>A rig, a water model or a plant trial for each question</td><td>Your team or a test lab</td></tr>
</table>
<h2>What the pieces cost</h2>
<p>Most CFD vendors do not publish list prices. They quote each customer, and the price depends on which physics you need, how many cores you run on and how long you sign for. The table gives what is published, and benchmark ranges where it is not. Prices were checked in November 2026 and are in US dollars unless marked; where a source is older, its date is given.</p>
<table>
<tr><th>Item</th><th>Cost</th><th>Status</th></tr>
{prt}
</table>
<p>A few points stand out. A desktop tool built into CAD, such as SolidWorks Flow Simulation, has the lowest entry price, but only if you already use that CAD system. The general-purpose solvers (Fluent, STAR-CCM+, COMSOL) cost more and do more, and you will need a quote. Cloud computing is cheap per hour: at about US$0.10 a core-hour, a typical study that needs {f0(c["core"])} core-hours costs about {usd(c["core"] * D["coreHr"])} to run. Consultants publish ranges, not prices, because the work varies so much, and the most specific published ranges are three years old.</p>
<h2>The cost model</h2>
<p>To compare the routes, each one is split into a fixed cost (licences, hardware, training, setting up) and a cost per study (engineer hours, computing, a consultant&rsquo;s fee or a test). Over three years, with {im("N")} studies a year:</p>
{tot_eq}
<p>where {im("F")} is the fixed cost over the three years, {im("v")} the cost of one study once people are trained, and {im("f_1")} how much longer studies take in the first year while they learn. Outsourcing and testing have no fixed cost and no learning year, so for them the bracket is simply 3. For cloud CFD the computing cost is counted three times, without the first-year factor. The model is undiscounted and leaves out the value of a faster answer; both are discussed below.</p>
<p>The assumptions behind the in-house routes are in the next table. Where a price is quote only, the figure is an assumption, and you can replace any of them in Figure&nbsp;2.</p>
<table>
<tr><th>Assumption</th><th>Value</th><th>Basis</th></tr>
{asmt}
</table>
<p>The work per study depends on how hard the question is. All of these figures are assumptions. The consultant prices are scaled from the 2022&ndash;23 US figures of about US$2,000 (simple) to US$20,000 (complex); the US$25,000 complex price is above that range, to allow for prices since. The test prices have no published source.</p>
<table>
<tr><th>Study</th><th>Engineer hours, in house</th><th>Core-hours</th><th>Consultant price</th><th>Physical test</th></tr>
{cxt}
</table>
<h2>When each route pays</h2>
{fig(fig_curve_both(), 1, "Three-year cost against the number of typical studies a year. Outsourcing grows in a straight line. The in-house routes start high and grow more slowly. The circles mark where cloud CFD and a bought licence first cost no more than outsourcing.")}
<p>For the typical study, cloud CFD is first cheaper than outsourcing at {pl["breakeven"]["cloud"]} studies a year, {"a bought licence and open source both at " + str(pl["breakeven"]["buy"]) if pl["breakeven"]["buy"] == pl["breakeven"]["build"] else "a bought licence at " + str(pl["breakeven"]["buy"]) + " and open source at " + str(pl["breakeven"]["build"])}. Simple studies are cheap to buy, so it takes many of them before in-house work pays; complex ones are dear to buy, so it pays sooner:</p>
<table>
<tr><th>Study</th><th>Cloud CFD</th><th>Buy a licence</th><th>Build with open source</th></tr>
{be_rows}
</table>
<p>The numbers are the studies a year from which each route costs no more than outsourcing over three years. The cloud column rests on the assumed US$10,000 subscription, and at two typical studies a year the gap is small ({money(R["n2_typical"]["cloud"])} against {money(R["n2_typical"]["out"])}). At US$20,000 a year the cloud break-even for typical studies moves to {R["cloud_sub_sensitivity"]["20000"]}, at US$30,000 to {R["cloud_sub_sensitivity"]["30000"]}. Between one and two studies a year, cloud or outsourcing is within the uncertainty of that assumption; let a real quote decide. Open source never catches up on complex studies in this model: it saves the licence, but the extra hours of learning and scripting on hard cases cost more than a consultant who does this work every week. With a staff cost lower than US${f0(D["rate"])} an hour, or an engineer who already knows OpenFOAM, it does catch up. Try it in Figure&nbsp;2.</p>
{calc_box()}
<p>The three starting cases give these three-year costs:</p>
<table>
<tr><th>Route</th><th>One typical study a year</th><th>Twelve typical studies a year</th><th>Two complex studies a year</th></tr>
{res_rows}
</table>
<p>A Vancouver plant that needs one study a year should outsource it: {money(r(pl, "out"))} over three years against {money(r(pl, "cloud"))} for the cheapest in-house route. An equipment maker running a study every month is the opposite case: {NM[cheapest(mk)]} costs {money(r(mk, cheapest(mk)))}, against {money(r(mk, "out"))} to outsource. Two complex studies a year sit near the line, where the choice depends on the quotes you actually get. With the assumed test prices, CFD costs far less in every case than answering the same questions with physical tests alone, but that comparison assumes CFD can answer them, which is not always true.</p>
<h2>The costs that do not show on a quote</h2>
<ul>
<li><strong>The learning curve.</strong> A new CFD user is slow and, worse, confidently wrong. Budget months, not days, before you trust an in-house result, and plan to check the first studies against a consultant or a test.</li>
<li><strong>Validation.</strong> Every new kind of problem needs a check against a hand calculation or a measurement, as in {PL(5)}. That time is real and is not in any licence price.</li>
<li><strong>One person who knows how.</strong> If your only CFD engineer leaves, the licence and the know-how leave value on the table. Write down how each case is set up, and keep the case files.</li>
<li><strong>Licence lock-in.</strong> Case files from one commercial tool rarely open in another. A yearly lease stops when you stop paying; a perpetual licence still needs maintenance to stay current. Ask about the price after the first-year discount.</li>
<li><strong>Hardware and data.</strong> Big transient or two-phase cases need more cores and memory than a desktop has. Cloud capacity solves that, at a price, and means your geometry leaves the building: check the provider&rsquo;s data terms.</li>
<li><strong>The value of time.</strong> In-house CFD answers a question in days instead of weeks. For an equipment maker iterating on a design, that speed can matter more than the cost, and the model above does not count it.</li>
</ul>
<h2>Which route, when</h2>
<table>
<tr><th>Your situation</th><th>Route</th><th>Why</th></tr>
<tr><td>One study a year, or two with no quote for cloud CFD</td><td>Outsource</td><td>No fixed cost, and the consultant&rsquo;s experience is part of what you buy</td></tr>
<tr><td>A few studies a year, simple geometry, already on SolidWorks</td><td>CAD-embedded CFD</td><td>Low entry price, short learning curve, good for comparing designs</td></tr>
<tr><td>Several studies a year, varying size, no workstation</td><td>Cloud CFD</td><td>No hardware, pay for cores only when you run</td></tr>
<tr><td>Monthly studies on your own products</td><td>Buy a licence</td><td>Steady use pays for the seat; support and wizards save hours</td></tr>
<tr><td>Steady work, an engineer keen to learn, custom physics or many parallel runs</td><td>Build with open source</td><td>No licence or core limits; costs time to learn</td></tr>
<tr><td>Safety-critical or regulated answer, or physics CFD handles poorly (foams, some slurries, fouling)</td><td>Test, with CFD to plan the test</td><td>A measurement is the evidence; CFD narrows what to test</td></tr>
</table>
<h2>How to buy a CFD study well</h2>
<p>Most small companies will outsource at least their first studies, so it pays to buy them well. Write the scope around the decision, not the software, and ask for the checks the earlier parts of this series described.</p>
<table>
<tr><th>Ask for</th><th>Why</th><th>See</th></tr>
<tr><td>The question and the decision it supports, in one sentence</td><td>Keeps the study small and the answer usable</td><td>{PL(1)}</td></tr>
<tr><td>The inputs you supply: geometry, flows, fluid properties, operating cases</td><td>Most wrong answers start with wrong inputs</td><td>{PL(5)}</td></tr>
<tr><td>Solver, turbulence model and the reason for the choice</td><td>The model changes the answer more than the mesh on some problems</td><td>{PL(4)}</td></tr>
<tr><td>A mesh study on at least three meshes, with the grid convergence index</td><td>Shows how much of the answer is the mesh</td><td>{PL(3)}</td></tr>
<tr><td>Convergence: residuals and the monitored quantity flat</td><td>A result that is still moving is not a result</td><td>{PL(3)}</td></tr>
<tr><td>A check against a hand calculation or a measurement</td><td>Your own sanity check that the setup is right</td><td>{PL(5)}</td></tr>
<tr><td>Contours, vectors and streamlines on stated planes, with the scale shown, plus numbers on a line</td><td>Pictures alone hide as much as they show</td><td>{PL(2)}</td></tr>
<tr><td>The case files, in a format you can open, and the right to reuse them</td><td>The next study starts from this one</td><td></td></tr>
</table>
<p>Accept the study when those items are in the report, not when the pictures look right. Your engineer&rsquo;s {f0(D["review"])} hours of review in the model are for exactly this.</p>
<h2>Funding that can help</h2>
<p>Two federal programs can offset part of the cost for a Canadian company, but neither pays for routine design work. Check your case with the program or a tax adviser; this is not tax advice.</p>
<ul>
<li><strong>SR&amp;ED tax credits.</strong> Bill C-15 (Budget 2025 Implementation Act, No.&nbsp;1) received Royal Assent on March 26, 2026. For tax years beginning on or after December 16, 2024, the 35% refundable credit applies to up to CA$6 million of qualifying spending a year (up from CA$3 million) for Canadian-controlled private corporations, reduced as taxable capital rises from CA$15 million to CA$75 million, and eligible Canadian public corporations can now claim it too. Capital property acquired after December 15, 2024 is eligible again.{cite("ey")} Budget 2026, tabled November 5, 2026, proposes to add tests, technological validations and studies needed for the initial regulatory approval or certification necessary to commercialize a product or process, and the cost of registering and maintaining intellectual property developed in an SR&amp;ED project. These are proposals, not yet law.{cite("pwc26")} CFD work qualifies only as part of a systematic investigation aimed at a technological advance, such as working out, while developing new equipment, something standard practice cannot predict. Checking that a standard tank mixes is not.</li>
<li><strong>NRC IRAP.</strong> The Industrial Research Assistance Program supports incorporated, for-profit companies operating in Canada, with up to 500 employees, that develop and commercialize innovative, technology-driven products or services. You work with an industrial technology advisor; meeting the criteria or being invited to apply does not guarantee funding.{cite("irap")}</li>
</ul>
<h2>Common mistakes</h2>
<ul>
<li><strong>Comparing the licence with the consultant&rsquo;s fee.</strong> The fair comparison includes your engineer&rsquo;s hours, the learning year and the validation work.</li>
<li><strong>Buying the software before the first study.</strong> Outsource the first one or two, with your engineer watching. Then decide.</li>
<li><strong>Taking a study without the checks.</strong> A study without a mesh study, convergence and a validation check is a picture, not an answer.</li>
<li><strong>Expecting CFD to remove all testing.</strong> It cuts the number of tests and points them at the right question. Some physics still needs a measurement.</li>
</ul>
<h2>Key points</h2>
<ul>
<li>For one study a year, outsourcing is cheapest. In this model the in-house routes pay from about {pl["breakeven"]["cloud"]} to {pl["breakeven"]["buy"]} typical studies a year; the cloud figure depends on the subscription you are quoted.</li>
<li>Staff time, not the licence, is the largest cost of in-house CFD. Open source saves the licence and costs learning time.</li>
<li>Most vendors quote rather than publish prices. Get quotes, and put them into the calculator.</li>
<li>Buy studies with a scope built around the decision and with the acceptance checks of this series: mesh study, convergence, model choice, validation.</li>
<li>With the assumed test prices, CFD is far cheaper than testing every question, but it does not replace every test.</li>
</ul>
<p>This is the last part of the CFD series. Start again from {PL(1)}, or see the equipment sizing series, where <a href="sizing-an-agitator-impeller-types-flow-patterns-and-power.html">the agitator</a> and <a href="sizing-a-reactor-jacket-jacket-types-area-and-cooling-capacity.html">the reactor jacket</a> posts show schematic flow fields; solved versions are planned for Chmltech Online Journal papers.</p>
<h2>Sources</h2>
<p>Prices checked November 2026. Figures quoted from these pages are the sources&rsquo; own; ranges from resellers and blogs are benchmarks, not quotes.</p>
<ol class="cfd6-src">@@SOURCES@@</ol>
<p class="oee-note"><em>The costs, hours and test prices marked as assumptions are illustrative and do not replace quotes for your project. Prices are in US dollars unless marked.</em></p>
<script src="../assets/js/cfd6.js" defer></script>{mathjs()}"""
    body = number_cites(body)
    body = nowrap(body, [(1, 0, 22), (2, 0, 30), (2, 2, 18), (5, 1, 14), (5, 2, 14), (5, 3, 14), (6, 0, 20)])
    return dict(slug=SLUG, title="Buy, Outsource or Build: What CFD Costs a Small Company",
                desc="The three-year cost of buying a CFD licence, cloud CFD, outsourcing, open source or physical tests, with a calculator and a buying checklist.",
                cats=["process-engineering"], tags=["CFD", "computational fluid dynamics", "CFD cost", "OpenFOAM", "simulation software", "process engineering"],
                body=body, date=DATE, author="Quak Foo Lee", read="12 min read", series=SER, cover_label="CFD for process engineers",
                related=[P[0], P[4], "sizing-a-line-velocity-pressure-drop-and-pipe-schedule"])


if __name__ == "__main__":
    a = article()
    json.dump(a, open(os.path.join(HERE, a["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", a["slug"], len(a["desc"]))
