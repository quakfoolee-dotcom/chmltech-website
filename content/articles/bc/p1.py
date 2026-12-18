"""Business Central series, Part 1 (Draft V3): is Business Central the right ERP for your SME?
Fit, functional coverage, Canadian specifics, migration from QuickBooks, implementation, three-year cost (distributor and
manufacturer examples), partner selection and risks. Calculator: three-year cost of ownership (assets/js/bc1.js)."""
from bcommon import (Fig, callout, stats, plink, cite, slider, calc, kpi, svg_open, txt, rect, line, C, defs, box, diamond, path, legend)

SLUG = "is-business-central-the-right-erp-for-your-sme"
TITLE = "Is Microsoft Dynamics 365 Business Central the Right ERP for Your SME? A 2026 Guide"
DESC = ("When to move from QuickBooks to Business Central, what Essentials and Premium cover, Canadian specifics, migration, "
        "and a three-year cost model.")
TAGS = ["Business Central", "Dynamics 365", "ERP selection", "QuickBooks to ERP", "Business Central pricing", "SME ERP",
        "ERP implementation", "Canada"]
READ = 19

f = Fig()

# ---------- worked-example numbers (CAD; US-sourced ranges at 1.44) ----------
FX = 1.44
EX = {
    "coast": dict(name="Coastline Supply", full=12, tm=18, price=108.50, impl=(25, 45), apps=(5, 30)),
    "harb": dict(name="Harbourline Fabrication", full=15, tm=25, price=149.20, impl=(45, 90), apps=(5, 30)),
}


def model(e, i):
    lic = e["full"] * e["price"] * 12 + e["tm"] * 10.90 * 12
    impl = e["impl"][i] * 1000 * FX
    apps = e["apps"][i] * 1000 * FX
    sup = 0.25 * impl
    return dict(lic=lic, impl=impl, apps=apps, sup=sup, y1=lic + impl + apps, y23=lic + apps + sup,
                tot=lic * 3 + impl + apps * 3 + sup * 2)


R = {k: (model(e, 0), model(e, 1)) for k, e in EX.items()}
n0 = lambda v: f"{round(v):,}"


def fig_tree():
    u = "p1t"
    s = svg_open(760, 470, "Decision tree: is Business Central a fit, and which edition") + defs(u)
    s += box(280, 8, 200, 42, "Your business today", "#f1f3f6", C["grey"], 13, "700")
    s += diamond(380, 112, 310, 88, "Do you need more than accounting?|inventory, purchasing, order flow")
    s += box(565, 90, 185, 44, "Stay on QuickBooks or Xero|plus add-on apps", "#ffffff", C["grey"], 11.5)
    s += diamond(380, 242, 250, 82, "Does your team already|work in Microsoft 365?")
    s += box(15, 220, 200, 44, "Compare widely: Odoo,|NetSuite, Acumatica, BC", "#ffffff", C["navy"], 11.5)
    s += diamond(380, 362, 250, 82, "Do you manufacture or|run service jobs?")
    s += box(565, 340, 185, 44, "Business Central|Premium", "#e6f4f1", C["teal"], 12.5, "700")
    s += box(15, 340, 200, 44, "Business Central|Essentials", "#e6f4f1", C["teal"], 12.5, "700")
    s += box(150, 418, 460, 40, "Want Copilot and agents? Choose Business Central online, not on-premises",
             "#fff7e6", C["amber"], 12, "600", dash="5 4")
    s += path([(380, 50), (380, 68)], u)
    s += path([(535, 112), (565, 112)], u) + txt(550, 104, "No", 11.5, C["mute"], "middle", "600")
    s += path([(380, 156), (380, 201)], u) + txt(390, 183, "Yes", 11.5, C["mute"], "start", "600")
    s += path([(255, 242), (215, 242)], u) + txt(235, 234, "No", 11.5, C["mute"], "middle", "600")
    s += path([(380, 283), (380, 321)], u) + txt(390, 306, "Yes", 11.5, C["mute"], "start", "600")
    s += path([(505, 362), (565, 362)], u) + txt(535, 354, "Yes", 11.5, C["mute"], "middle", "600")
    s += path([(255, 362), (215, 362)], u) + txt(235, 354, "No", 11.5, C["mute"], "middle", "600")
    return s + "</svg>"


def fig_phases():
    """Implementation plan for the distributor example: phases on a 20-week scale (planning assumption)."""
    W, H = 760, 330
    s = svg_open(W, H, "Implementation phases for a 30-person distributor over about 20 weeks")
    x0, x1, top = 210, 740, 40
    wk = (x1 - x0) / 20
    for w in range(0, 21, 2):
        X = x0 + w * wk
        s += line(X, top - 8, X, 300, C["light"])
        s += txt(X, top - 14, f"W{w}", 11, C["mute"], "middle")
    phases = [("1 Plan and design", 0, 3, C["navy"]), ("2 Set up and configure", 2, 7, C["blue"]),
              ("3 Data migration (2 trial loads)", 5, 12, C["blue"]), ("4 Integrations and apps", 6, 13, C["blue"]),
              ("5 Test with real transactions", 11, 16, C["teal"]), ("6 Train key users", 13, 17, C["teal"]),
              ("7 Cutover and go-live", 17, 18, C["amber"]), ("8 Hypercare (first two weeks)", 18, 20, C["amber"])]
    for i, (name, a, b, col) in enumerate(phases):
        y = top + 6 + i * 31
        s += txt(x0 - 10, y + 15, name, 12.5, C["ink"], "end", "600")
        s += rect(x0 + a * wk, y + 2, (b - a) * wk, 20, col, 4)
    s += txt(20, 322, "Weeks from kick-off. A planning assumption for a 30-person distributor with a tight first phase, not a benchmark.",
             11.5, C["mute"], "start", italic=True)
    return s + "</svg>"


def fig_tco():
    """Three-year cost, stacked by component, low and high case for both examples."""
    W, H = 760, 380
    s = svg_open(W, H, "Three-year cost of ownership in CAD for the distributor and manufacturer examples, low and high cases")
    x0, x1, top, bot = 90, 740, 40, 300
    hi = 450000
    Y = lambda v: bot - v / hi * (bot - top)
    for v in range(0, 450001, 100000):
        s += line(x0, Y(v), x1, Y(v), C["light"])
        s += txt(x0 - 8, Y(v) + 4, f"{v//1000}k" if v else "0", 11, C["mute"], "end")
    cols = [("Licences (3 yrs)", C["navy"]), ("Implementation", C["blue"]), ("Add-on apps (3 yrs)", C["teal"]), ("Support (yrs 2–3)", C["amber"])]
    bars = [("Coastline|low", R["coast"][0]), ("Coastline|high", R["coast"][1]), ("Harbourline|low", R["harb"][0]), ("Harbourline|high", R["harb"][1])]
    bw = 90
    for i, (lab, m) in enumerate(bars):
        cx = x0 + 70 + i * 160
        parts = [m["lic"] * 3, m["impl"], m["apps"] * 3, m["sup"] * 2]
        acc = 0
        for (nm, col), v in zip(cols, parts):
            s += rect(cx - bw / 2, Y(acc + v), bw, Y(acc) - Y(acc + v), col, 0)
            acc += v
        s += txt(cx, Y(acc) - 7, f"${round(acc/1000):,}k", 12.5, C["ink"], "middle", "700")
        for j, t in enumerate(lab.split("|")):
            s += txt(cx, 318 + j * 15, t, 12, C["ink"], "middle", "600" if j == 0 else "400")
    lg, _ = legend([(c, c, n) for n, c in cols], x0, 22, 11.5)
    s += lg
    return s + "</svg>"


SIGNS = f.table(
    ["Sign", "What it often looks like once a business outgrows entry-level software", "What Business Central changes"],
    [["Stock lives in a spreadsheet", "Counts, reorder points and landed cost kept outside the books", "Items, locations, lots and costing post straight to the ledger"],
     ["Orders are retyped", "Sales orders keyed from email, then retyped as invoices", "Quote → order → shipment → invoice on one document trail"],
     ["Purchasing has no control", "POs in email; receipts not matched to bills", "Purchase orders, receipts and invoice matching with approval workflows"],
     ["Month-end takes over a week", "Exports, pivot tables and manual journals", "Standard reports, analysis views and Copilot analysis assist on live data"],
     ["Users or entities hit limits", "Plan user caps, a second company kept in a separate file", "No cap on the number of licensed users; several companies per environment, within Microsoft's limits"],
     ["Production is run from whiteboards", "Bills of material in Excel, jobs tracked on paper", "Production BOMs, routings, production orders and MRP (Premium)"]],
    "Six signs a growing SME has outgrown entry-level accounting software", num_cols=[])

COVER = f.table(
    ["Area", "What you get", "Edition"],
    [["Finance", "General ledger, dimensions, sales and purchase ledgers, bank management, budgets, multiple companies", "Essentials"],
     ["Sales and purchasing", "Quotes, orders, invoices, credit memos, purchase orders and receipts, approval workflows", "Essentials"],
     ["Inventory and costing", "Items, variants, locations, item tracking; costing methods Average, FIFO, LIFO, Standard and Specific", "Essentials"],
     ["Warehouse", "Locations, zones and bins, receipts, put-aways, picks and shipments", "Essentials"],
     ["Supply planning", "Requisition and planning worksheets for purchase and transfer orders", "Essentials"],
     ["Projects", "Project budgets, resources, time sheets and project invoicing", "Essentials"],
     ["Manufacturing", "Production BOMs, routings, work and machine centres, production orders, MPS and MRP", "Premium"],
     ["Service management", "Service orders, contracts and service items", "Premium"]],
    "What Business Central covers out of the box, by edition", num_cols=[],
    foot="Sources: Microsoft pricing page " + cite("ms_price") + ", costing methods " + cite("costing") + ", manufacturing " + cite("mfg", "prod_planning")
         + " and warehouse management " + cite("wh") + ".")

CANADA = f.table(
    ["Canadian need", "What Business Central does", "What to plan for"],
    [["GST/HST, PST and QST", "Canadian sales tax setup and reporting, unrealized sales tax, use tax and purchase tax", "Have your accountant review tax areas, groups and jurisdictions before go-live"],
     ["CRA year-end", "GIFI codes on G/L accounts for corporate tax schedules", "Map GIFI codes while you design the chart of accounts"],
     ["Paying suppliers", "Electronic payments and bank deposits in the Canadian version", "Confirm your bank's file format with your partner"],
     ["Payroll", "Not built in; payroll journals are imported from a provider, or a payroll app is added", "Keep your payroll provider or budget for a payroll app"],
     ["Two currencies", "Multi-currency for customers, vendors and banks (CAD and USD)", "Decide exchange-rate sources and revaluation timing"],
     ["French", "Copilot coverage in French (Canada) varies by feature: the Payables and Sales Order agents, analysis assist, bank reconciliation, marketing text and summaries support it; sales line suggestions, autofill and item substitutions do not", "Check each Copilot feature you need in French"]],
    "Canadian specifics to settle before you sign", num_cols=[],
    foot="Sources: Canadian local functionality " + cite("ca_local") + "; payroll " + cite("pay_import", "ceridian") + "; Copilot language coverage " + cite("region") + ".")

MIGRATE = f.table(
    ["Data", "QuickBooks Online extension", "Practical approach"],
    [["Customers, vendors, items, chart of accounts", "Migrated", "Clean duplicates and inactive records first"],
     ["Opening G/L balances", "Beginning balance transaction migrated", "Reconcile trial balance at cutover"],
     ["Open customer and vendor documents", "Migrated at full amounts; partial payments must be fixed by hand", "Apply payments in QuickBooks before migrating"],
     ["Open sales and purchase orders", "Not migrated", "Re-enter or load with a configuration package"],
     ["Transaction history", "Not in the list of migrated data", "Keep QuickBooks read-only for look-ups and audits"],
     ["Inventory quantities and costs", "Items and on-hand quantities migrated", "Count at cutover anyway; adjust the migrated quantities and check unit costs before posting"]],
    "What moves over from QuickBooks, and what does not", num_cols=[],
    foot="Sources: QuickBooks Online and QuickBooks Desktop migration extensions " + cite("qbo_mig", "qbd_mig") + ". Practical approach: Chmltech's recommendation.")

COSTS = f.table(
    ["System", "Published list price", "Notes"],
    [["Business Central Essentials", "CAD 108.50 per user/month (US$80), paid yearly", "Finance, sales, purchasing, inventory, projects, warehouse"],
     ["Business Central Premium", "CAD 149.20 per user/month (US$110), paid yearly", "Essentials plus manufacturing and service orders"],
     ["Business Central Team Members", "CAD 10.90 per user/month (US$8), paid yearly", "Read, approve, quotes, time sheets; not full posting"],
     ["QuickBooks Online Advanced (Canada)", "CAD 255 per month for new clients from 4 March 2027 (announced list)", "Accounting-led; inventory and order features are lighter than an ERP's"],
     ["Odoo Standard / Custom", "About US$31 / US$61 per user/month after the first-year discount (US list; Canadian pricing differs)", "All apps; Custom adds Studio, multi-company, external API"],
     ["NetSuite, Acumatica", "No public list price (partner quote)", "NetSuite: base fee plus users and modules; Acumatica: by applications and resources used, not per user"]],
    "Licence list prices checked December 2026 (QuickBooks: announced 2027 price), before tax and partner discounts", num_cols=[],
    foot="Sources: Microsoft Canada and US " + cite("ms_price_ca", "ms_price") + ", Intuit Canada " + cite("qbo_ca") + " and Odoo " + cite("odoo") + " pricing pages; ERP Research for Odoo renewal prices " + cite("erpr_odoo") + "; AlphaVima for vendors without public prices " + cite("alpha") + ". Check each vendor's page on the day you buy.")


def tco_rows(k):
    lo, hi = R[k]
    e = EX[k]
    ed = "Essentials" if e["price"] < 120 else "Premium"
    return [[f"{e['full']} {ed} users + {e['tm']} Team Members (per year)", n0(lo["lic"]), n0(hi["lic"]), f"{e['full']} × CAD {e['price']:.2f} + {e['tm']} × CAD 10.90, × 12"],
            ["Partner implementation (one-off)", n0(lo["impl"]), n0(hi["impl"]), f"US${e['impl'][0]}k–{e['impl'][1]}k × 1.44"],
            ["Add-on apps (per year)", n0(lo["apps"]), n0(hi["apps"]), "US$5k–30k × 1.44"],
            ["Support from year two (per year)", n0(lo["sup"]), n0(hi["sup"]), "About 25% of implementation a year (ERP Research); year one assumed covered by the implementation's hypercare"],
            ("b", ["Year one", n0(lo["y1"]), n0(hi["y1"]), "Licences + implementation + apps"]),
            ["Years two and three (each)", n0(lo["y23"]), n0(hi["y23"]), "Licences + apps + support"],
            ("b", ["Three-year total", n0(lo["tot"]), n0(hi["tot"]), "Excludes agent usage and internal staff time"])]


TCO_C = f.table(["Coastline Supply (distributor, Essentials)", "Low (CAD)", "High (CAD)", "Basis"], tco_rows("coast"),
                "Three-year cost model for Coastline Supply, a fictional 30-person Vancouver distributor", num_cols=[1, 2])
TCO_H = f.table(["Harbourline Fabrication (manufacturer, Premium)", "Low (CAD)", "High (CAD)", "Basis"], tco_rows("harb"),
                "Three-year cost model for Harbourline Fabrication, a fictional 40-person Vancouver metal fabricator", num_cols=[1, 2],
                foot="Licences at Microsoft's Canadian list prices " + cite("ms_price_ca") + ". Implementation, app and support ranges are US-sourced "
                     + cite("erpr_cost", "mdw_isv") + " and converted at an assumed 1.44 CAD per US dollar (mid-December 2026). Harbourline uses the "
                     "10–25 user band for Coastline because only 12 people need full licences and the scope is standard distribution; Harbourline sits in the 25–60 band on both user count (40) and scope (BOMs, routings, costing).")

PARTNER = f.table(
    ["Ask the partner", "A good answer sounds like"],
    [["Show us a live system for a business like ours", "A demo in your industry, using your item and order examples, not a generic script"],
     ["Who will do the work, and how many hours each?", "Named consultants, a role-by-role estimate and what you must supply"],
     ["What is fixed price and what is time and materials?", "Fixed scope for core setup and migration; clear rates for change requests"],
     ["Which add-on apps do you resell, and why?", "Apps chosen for your gaps, with their yearly cost and who supports them"],
     ["How do you handle Microsoft's monthly updates?", "A test routine in a sandbox and a named contact for update issues"],
     ["What happens in the first month after go-live?", "Daily check-ins in week one and support through the first month-end"]],
    "Six questions that separate ERP partners", num_cols=[])

RISKS = f.table(
    ["Risk", "How it shows up", "Prevention"],
    [["Scope creep", "Every department adds a wish list in month two", "A written phase-one scope and a parking lot for phase two"],
     ["Dirty master data", "Duplicate customers and items carried into the new system", "Clean and de-duplicate before the first trial load"],
     ["Customizing too early", "Code written to copy old spreadsheets", "Run standard processes for three months, then decide"],
     ["Too few internal hours", "Key users miss testing because the day job wins", "Back-fill or reduce workload for two to three key users"],
     ["Weak testing", "First month-end fails in production", "Test a full order-to-cash and procure-to-pay cycle with real data"],
     ["Costing chosen in a hurry", "Wrong costing method on items that already have transactions", "Decide costing methods before go-live; they cannot be changed once items have transactions without replacing the item and moving its stock, a costly clean-up"]],
    "Implementation risks and how to prevent them", num_cols=[],
    foot="Costing method rule: Microsoft Learn " + cite("costing") + ". Other rows: Chmltech's recommendations.")

SCRIPT = """
const presets={coast:{full:12,tm:18,price:108.5,impl:35,apps:15,sup:25,fx:1.44},harb:{full:15,tm:25,price:149.2,impl:65,apps:15,sup:25,fx:1.44}};
function update(){const n=val('full'),t=val('tm'),p=val('price'),im=val('impl')*1000*val('fx'),ap=val('apps')*1000*val('fx'),su=val('sup')/100*im;
 const lic=n*p*12+t*10.9*12, y1=lic+im+ap, y23=lic+ap+su, tot=y1+2*y23;
 put('o_lic',fmt.money0(lic),'');put('o_y1',fmt.money0(y1),'');put('o_y23',fmt.money0(y23),'');put('o_tot',fmt.money0(tot),'');}
wireCalc(update,presets);
"""


def calculator():
    sl = (slider("full", "Full users", 1, 100, 1, 12)
          + slider("tm", "Team Members", 0, 150, 1, 18)
          + slider("price", "Full-user list price (CAD; 108.5 Essentials, 149.2 Premium)", 108.5, 149.2, 40.7, 108.5)
          + slider("impl", "Partner implementation (US$ thousands)", 10, 200, 5, 35)
          + slider("apps", "Add-on apps (US$ thousands per year)", 0, 60, 1, 15)
          + slider("sup", "Yearly support, % of implementation", 10, 35, 1, 25, "%")
          + slider("fx", "CAD per US dollar", 1.30, 1.55, 0.01, 1.44))
    out = (kpi("o_lic", "Licences per year (CAD)", "Canadian list prices")
           + kpi("o_y1", "Year one (CAD)", "licences + implementation + apps")
           + kpi("o_y23", "Years two and three, each (CAD)", "licences + apps + support")
           + kpi("o_tot", "Three-year total (CAD)", "before agent usage and staff time"))
    return calc("Three-year cost of ownership", "Load an example, then set your own users and partner quotes. The examples start at a middle case (implementation US$35k for Coastline and US$65k for Harbourline, apps US$15k a year), so their totals of about CAD 194,000 and CAD 296,000 sit between the low and high columns above.",
                [("coast", "Coastline (distributor)"), ("harb", "Harbourline (manufacturer)")], sl, out)


cl, ch = R["coast"]
hl, hh = R["harb"]

BODY = f"""
<p class="lead">Many growing Canadian SMEs reach the same point: the accounting package still works, but the business has grown
around it. Stock sits in a spreadsheet, orders are typed twice, production runs from a whiteboard and month-end takes a week.
This first part of an eight-part series asks the plain question first: is Microsoft Dynamics 365 Business Central the right next
system for you, what does it actually cover, and what will it cost over three years? The rest of the series then shows how to
automate it with Copilot, agents, Power Automate and your own AI.</p>

{stats([("CAD 108.50", "Essentials, per user/month", "US$80; Premium CAD 149.20"), ("CAD 10.90", "Team Members, per user/month", "US$8; approve, read, quote"),
        ("Online only", "Copilot and agents", "not on-premises")])}

<p>Two fictional companies run through the series. <b>Coastline Supply</b> is a 30-person Vancouver wholesale distributor with
about 1,200 SKUs, QuickBooks Online Advanced and stock in spreadsheets. <b>Harbourline Fabrication</b> is a 40-person Vancouver
metal fabricator that builds custom railings, brackets and enclosures to order, with bills of material in Excel and jobs tracked
on paper. Neither is a client; their numbers are illustrative.</p>

<h2 id="what">What Business Central is</h2>
<p>Business Central is Microsoft's ERP for small and mid-sized companies: finance, sales, purchasing, inventory, projects and
warehousing in one cloud system, with manufacturing and service management in the higher edition {cite("ms_price")}. It sits
inside the Microsoft stack you may already pay for. People with eligible Microsoft 365 plans in a company that has at least one
Business Central licence can read Business Central data inside Teams at no extra cost {cite("ms_lic")}.</p>
<p>AI is a big part of the 2026 pitch. Microsoft has moved from Copilot features that suggest things to agents that prepare work
for a person to approve: the Payables Agent, for example, drafts purchase invoices from incoming vendor PDFs, with a person
reviewing each draft {cite("plan_w1", "pa_over")}. That matters for the rest of this series, but it is not a reason on its own to choose an
ERP. Fit comes first.</p>

<h2 id="signs">Six signs you have outgrown your accounting software</h2>
{SIGNS}
<p>If two or more of these describe your company, an ERP is worth pricing. If none do, you are probably better served by your
current package plus a few well-chosen apps. That is a real answer, not a consolation prize: an ERP you do not need is an
expensive way to slow down a small team.</p>
<p>Coastline ticks the first four rows. Harbourline ticks five, including the last: its estimator builds a quote from an Excel
bill of material, the shop floor works from printed travellers, and nobody can say what a finished railing actually cost until
the month is closed. For Harbourline the question is not whether to move, but whether Business Central's manufacturing is deep
enough. We come back to that below.</p>

<h2 id="tree">A quick fit test</h2>
{f.figure(fig_tree(), "Fit test for Business Central. The Microsoft 365 question matters because Outlook, Teams and Excel integration is where much of the day-to-day saving comes from. Even on the Yes path, get at least one competing quote.")}
<p>Three questions decide most cases. First, do you need operations in the system (inventory, purchasing and order flow), or
only better accounting? Second, does your team already work in Outlook, Teams and Excel? Business Central's value grows with
that overlap. Third, do you manufacture or run service jobs? That sets the edition.</p>

<h2 id="cover">What it covers, function by function</h2>
{COVER}
<p>Three details in that table deserve attention before you sign.</p>
<p><b>Costing.</b> Business Central supports Average, FIFO, LIFO, Standard and Specific costing, and it will not let you change
an item's costing method once the item has transactions {cite("costing")}. A distributor like Coastline usually chooses Average or
FIFO; a manufacturer like Harbourline often uses Standard cost for manufactured items so it can see variances. Decide this in
design, with your accountant, not in week twelve.</p>
<p><b>Manufacturing depth.</b> Premium covers production BOMs, routings, work and machine centres, production orders and a
planning worksheet that runs the master production schedule (MPS) and material requirements planning (MRP)
{cite("mfg", "prod_planning")}. Two limits matter for a job shop. The MPS/MRP run assumes infinite capacity, so its suggestions
ignore how full a work centre already is {cite("mrp")}. Business Central can rough-cut load capacity-constrained work centres, but
it has no detailed or optimizing scheduler and no capacity levelling inside planning {cite("plan_concepts")}. Harbourline can plan materials in Business Central but will need a scheduling add-on or a
disciplined weekly capacity review if its welding bay is the bottleneck.</p>
<p><b>Warehouse.</b> Bins, zones, receipts, put-aways, picks and shipments are standard in both editions; zones and
directed put-away and pick need advanced warehouse setup on the location {cite("wh")}. Coastline should still start with simple bin
locations and move to directed picking only once item and location data are clean.</p>

<h2 id="canada">Canadian specifics</h2>
{CANADA}
<p>Payroll is the one that catches people out. Business Central does not calculate or run payroll; Microsoft documents importing
payroll transactions from a provider {cite("pay_import")}, including Ceridian PowerPay in Canada {cite("ceridian")}, and payroll apps
are available from partners {cite("payroll")}. For
most SMEs the simplest answer is to keep the current payroll provider and import one summary journal per pay run.</p>

<h2 id="migrate">Moving from QuickBooks</h2>
<p>Microsoft ships migration extensions for QuickBooks Online and QuickBooks Desktop inside the Data Migration assisted setup guide
{cite("qbo_mig", "qbd_mig")}. They are useful, but narrower than many owners expect.</p>
{MIGRATE}
<p>Migrated transactions arrive unposted so you can review them before posting {cite("qbd_mig")}. The QuickBooks Desktop exporter
works only with QuickBooks 2017 and 2018 {cite("qbd_mig")}, so most Desktop users will rely on their partner's templates instead.
For both companies we would migrate master data and open balances, start with a clean ledger at the beginning of a fiscal month,
and keep QuickBooks read-only for history. Moving years of transaction detail rarely pays for itself.</p>

<h2 id="implement">What an implementation looks like</h2>
{f.figure(fig_phases(), "A planning view of a phase-one implementation for Coastline Supply. Data migration runs twice before cutover; testing uses real orders and invoices.")}
<p>Coastline's phase one is finance, purchasing, inventory and sales, live in about eighteen weeks, with hypercare running through the first month-end (about week 22). Harbourline's phase one adds
production BOMs, routings and production orders, so we would plan for a longer test period and go live at the start of a quiet
month, not before a busy season. In both cases, three things decide whether the timeline holds: two or three key users who get
real time for the project, master data cleaned before the first trial load, and a full test of order-to-cash and
procure-to-pay with real transactions before cutover.</p>
{callout("Rule of thumb for seats", "<p>Give a full licence to anyone who posts, ships, buys, produces or closes the books. Give Team Members to people who approve, look things up or prepare quotes. Review the split every quarter: full seats used only for approvals are an easy licence saving to check for.</p><p>Team Members cannot post production output. Harbourline's shop floor would record output on shared terminals under Device licences (US$45 each per month from November 2025 " + cite("ms_price_blog") + "; check the CAD price) or through a shop-floor data-capture app; the cost models in this article leave them out.</p>")}

<h2 id="editions">Editions and licensing rules</h2>
<p>Essentials covers finance, sales and marketing, purchasing, inventory, supply chain planning, projects and warehouse
management; Premium adds service order management and manufacturing {cite("ms_price")}. In Canada the list prices are
CAD 108.50 for Essentials, CAD 149.20 for Premium and CAD 10.90 for Team Members per user per month, paid yearly
{cite("ms_price_ca")}. Microsoft raised list prices in its 2025 update, from US$70 to US$80 for Essentials and from US$100 to US$110
for Premium, and raised the storage that comes with each licence at the same time {cite("ms_price_blog")}.</p>
<p>Team Members cost CAD 10.90 (US$8) and can read data, update existing records, approve workflow tasks, work on sales and
purchase quotes and fill in time sheets {cite("ms_price", "ms_lic")}. Each tenant may add up to three external accountant licences
{cite("ms_lic")}. One cost guide says Essentials and Premium cannot be mixed in the same tenant {cite("erpr_cost")}; Microsoft's own
guidance says they can run in separate environments on the same tenant, with each user reaching only the environment they are
licensed for {cite("ms_lic")}. In practice most SMEs pick one edition for everyone, which is why Harbourline puts all fifteen full
users on Premium.</p>

<h2 id="cost">What it really costs over three years</h2>
<p>The licence is the smallest line in year one. One cost guide puts partner implementation at US$25,000–45,000 for a small
business with 10–25 users and US$45,000–90,000 for 25–60 users, with yearly support at roughly a quarter of the implementation
cost {cite("erpr_cost")}. Add-on apps for warehouse, EDI or scheduling typically add US$5,000–30,000 a year {cite("mdw_isv")}.</p>
{COSTS}
<p>The comparison is not like for like. QuickBooks Online Advanced is a company-level accounting subscription; Intuit Canada's
announced list price is CAD 255 a month for new clients from 4 March 2027 and for existing clients from 1 April 2027
{cite("qbo_ca")}, so check today's price on Intuit's site. Odoo publishes per-user prices for its all-apps plans
{cite("odoo", "erpr_odoo")}. NetSuite and Acumatica do not publish list prices, so any figure you see for them is an estimate until
a partner quotes {cite("alpha")}. Ask every vendor for the same thing: a three-year cost for your user count, with implementation,
apps and support itemized.</p>

<h3 id="examples">The two examples, three years out</h3>
{TCO_C}
{TCO_H}
{f.figure(fig_tco(), "Three-year cost by component for both examples, low and high case. Implementation dominates the first year; licences and apps dominate the following years.")}
<p>Coastline's licences are about CAD {round(cl['lic']/1000)},000 a year, and its three years land between about
CAD {round(cl['tot']/1000)},000 and CAD {round(ch['tot']/1000)},000. Harbourline's three years land between about
CAD {round(hl['tot']/1000)},000 and CAD {round(hh['tot']/1000)},000, mainly because manufacturing setup lifts implementation. In
both cases the gap between low and high comes from two decisions the owner controls: how much the partner does versus the team,
and how many add-on apps are bought in year one. Neither figure includes agent usage, which {plink(4)} prices separately, or the
internal time of the people who run the project.</p>

<h3 id="calc">Model your own three years</h3>
{calculator()}

<h2 id="partner">Choosing a partner</h2>
{PARTNER}
<p>Ask for references from companies of your size in your industry, and call them yourself. Ask what went wrong and how the
partner handled it; every implementation has a bad week, and the answer tells you more than the demo.</p>

<h2 id="risks">What usually goes wrong</h2>
{RISKS}

<h2 id="online">Online or on-premises: AI decides it</h2>
<p>Microsoft offers Copilot and agents only in Business Central online, not on-premises {cite("plan_w1")}. If you want anything in
Parts 3 to 8 of this series, choose online. Copilot features are included in the licence, but agents such as the Payables Agent
are billed separately in Copilot Credits and need an Azure subscription {cite("ms_price")}; {plink(4)} covers that cost.</p>
<p>For Canadian data, the country version you choose for an environment sets where its data is stored {cite("sov")}, and Microsoft
runs two Canadian regions, Canada Central in Toronto and Canada East in Québec City {cite("azure_ca")}. Copilot is different. For
environments hosted in Canada, Microsoft's data-movement page says the Azure OpenAI service used by Copilot is in the United
States, the "Allow data movement" setting is on by default, and turning it off makes Copilot features unavailable
{cite("data_move")}. That page does not cover Microsoft Copilot in Business Central version 29 and later, which falls under
Microsoft 365 Copilot's privacy and residency commitments instead {cite("data_move")}. If your contracts or privacy notices
promise Canadian-only processing, review this with your partner before you switch Copilot on; {plink(3)} goes into detail.</p>
{callout("Release rhythm", "<p>Version 29 (2026 release wave 2) went live in early October 2026, and Microsoft has stopped publishing the old release-plan documents; new capabilities now appear on its AI at Work roadmap " + cite("plan_w1", "bc29") + ". Budget a few hours a month for someone to read what changed and test it in a sandbox.</p>", "note")}

<h2 id="takeaways">Key takeaways</h2>
<ul>
<li>Business Central fits SMEs that need inventory, purchasing and order flow in the books and already work in Microsoft 365.</li>
<li>Pick the edition by function: Premium only if you manufacture or run service jobs, and check that rough-cut capacity without a detailed scheduler is enough for your shop.</li>
<li>Settle Canadian specifics early: sales tax, GIFI codes, bank payment files and payroll, which is not built in.</li>
<li>Migrate master data and open balances from QuickBooks; keep history in QuickBooks read-only.</li>
<li>In the two examples, three years cost roughly CAD 130,000–281,000 for the distributor and CAD 209,000–414,000 for the manufacturer, before agent usage.</li>
<li>Choose online if you want Copilot or agents, and check the Copilot data-movement setting if Canadian processing matters to you.</li>
</ul>
<p>Next, {plink(2)} maps the automation stack in Business Central, from built-in approval workflows to AI agents, with a configured
example for each layer.</p>
"""
