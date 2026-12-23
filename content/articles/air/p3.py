"""AI Readiness series, Part 3: application list, integration grid, systems map, gap list and the handoff cost calculator."""
from aircommon import Fig, callout, plink, cite, svg_open, txt, rect, line, C, CASE, AIL

TITLE = "Map Your Systems Before You Buy AI: Applications, Integrations and Manual Handoffs"
DESC = ("How to list your software, draw what connects to what, find the retyping and shadow spreadsheets, and price each manual handoff "
        "before buying AI.")
TAGS = ["AI readiness", "systems map", "application inventory", "system integration", "manual data entry", "shadow spreadsheets",
        "API access", "ERP integration"]
SRC = {
    "sc_plan_q3": ("Statistics Canada: Analysis on planned use of artificial intelligence by businesses in Canada, third quarter of 2026 (1 October 2026)",
                   "https://www150.statcan.gc.ca/n1/pub/11-621-m/11-621-m2026013-eng.htm"),
    "ised_blue": ("Innovation, Science and Economic Development Canada: The SME AI adoption blueprint (December 2025)",
                  "https://ised-isde.canada.ca/site/ised/en/node/675"),
    "cccs_itam": ("Canadian Centre for Cyber Security: Using information technology asset management to enhance cyber security, ITSM.10.004 (April 2023)",
                  "https://www.cyber.gc.ca/en/guidance/using-information-technology-asset-management-itam-enhance-cyber-security-itsm10004"),
    "cccs_old": ("Canadian Centre for Cyber Security: Obsolete products, ITSAP.00.095 (July 2026)",
                 "https://www.cyber.gc.ca/en/guidance/obsolete-products-itsap00095"),
    "cccs_ot": ("Canadian Centre for Cyber Security and partners: Joint guidance on foundations for operational technology cyber security and asset inventory guidance for owners and operators (August 2025)",
                "https://cyber.gc.ca/en/news-events/joint-guidance-foundations-operational-technology-cyber-security-asset-inventory-guidance-owners-operators"),
    "cccs_cloud": ("Canadian Centre for Cyber Security: Recommended cyber security contract clauses for cloud services, ITSM.50.104 (October 2024)",
                   "https://www.cyber.gc.ca/en/guidance/recommended-cyber-security-contract-clauses-cloud-services-itsm50104"),
    "gc_api": ("Government of Canada Standards on APIs (updated August 2026)",
               "https://www.canada.ca/en/government/system/digital-government/digital-government-innovations/government-canada-standards-apis.html"),
    "panko": ("Panko, R.: What we don't know about spreadsheet errors today (arXiv 1602.02601)", "https://arxiv.org/pdf/1602.02601"),
    "entry": ("Garza and others, International Journal of Medical Informatics 195: Error rates of data processing methods in clinical research, a systematic review and meta-analysis (March 2025; free preprint PMC10775420)",
              "https://pmc.ncbi.nlm.nih.gov/articles/PMC10775420/"),
}
f = Fig()

# ---------- Figure 1: the systems map ----------
# Every link is one straight horizontal or vertical run between facing box edges, so nothing can cross.
HL, HW = 13, 13     # arrowhead length and width
STY = {"auto": (C["teal"], 3.2), "file": (C["blue"], 6), "hand": (C["red"], 2.6)}


def arrow(x1, y1, x2, y2, kind):
    """Shaft from box edge to the middle of the arrowhead's flat back; the tip touches the target box edge."""
    col, sw = STY[kind]
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    bx, by = x2 - dx * HL, y2 - dy * HL
    L = abs(bx - x1) + abs(by - y1)
    extra = ""
    if kind == "hand":                      # whole number of dashes, so the last dash ends on the arrowhead
        n = max(2, round((L + 6) / 16)); d = 10; extra = f' stroke-dasharray="{d} {(L - n * d) / (n - 1):.3f}"'
    # the nightly file is a double line: a wide stroke with a white core, both centred on the arrowhead's back
    core = f'<line x1="{x1}" y1="{y1}" x2="{bx}" y2="{by}" stroke="#ffffff" stroke-width="2.2"/>' if kind == "file" else ""
    pts = f"{x2},{y2} {bx - dy * HW / 2},{by - dx * HW / 2} {bx + dy * HW / 2},{by + dx * HW / 2}"
    return (f'<line class="a3-l" x1="{x1}" y1="{y1}" x2="{bx + dx * .3}" y2="{by + dy * .3}" stroke="{col}" stroke-width="{sw}"{extra}/>{core}'
            f'<polygon class="a3-h" points="{pts}" fill="{col}"/>')


def box(x, y, w, h, name, sub, kind=""):
    fill, st = {"sheet": ("#fff4e0", "#d9922e"), "off": ("#f3f5f8", C["grey"])}.get(kind, ("#ffffff", C["navy"]))
    return (rect(x, y, w, h, fill, 8, f'stroke="{st}" stroke-width="1.6"') + txt(x + w / 2, y + 25, name, 15, C["navy"], "middle", "700")
            + txt(x + w / 2, y + 44, sub, 12.5, C["mute"], "middle"))


def system_map():
    s = svg_open(860, 640, f"{CASE} systems map. Automatic: website to CRM. Nightly file: ERP to accounting. By hand: CRM, emailed purchase orders, "
                 "quoting spreadsheet and CAD into the ERP, and ERP to the production schedule. No link: payroll and HR, powder-coat line controller.")
    LX, LW, BH = 16, 216, 58; EX, EW = 408, 160; RX, RW = 700, 144
    ys = [16, 118, 218, 318, 418]; mid = lambda y: y + BH / 2
    # ERP block spans the four rows that feed it
    s += rect(EX, ys[1] - 6, EW, ys[4] + BH + 6 - ys[1] + 6, C["navy"], 10)
    ec = EX + EW / 2; ey = 262
    for i, (t, z, w) in enumerate([("ERP", 24, "700"), ("Own server, 2014", 13.5, "400"), ("Orders, inventory,", 13.5, "400"), ("bills of materials,", 13.5, "400"), ("purchasing", 13.5, "400")]):
        s += txt(ec, ey + (0 if i == 0 else 8) + i * 21, t, z, "#ffffff", "middle", w)
    left = [("Website", "Enquiry form", ""), ("CRM", "Cloud, 2022; 4 of 6 sales staff", ""), ("Microsoft 365", "Email, SharePoint", ""),
            ("Quoting spreadsheet", "Prices and quotes", "sheet"), ("CAD", "On 3 desktops", "")]
    for y, (n, sub, k) in zip(ys, left): s += box(LX, y, LW, BH, n, sub, k)
    s += arrow(LX + LW / 2, ys[0] + BH, LX + LW / 2, ys[1], "auto") + txt(LX + LW / 2 + 16, 100, "Enquiries", 13)
    for y, a, b in [(ys[1], "Customer details", "retyped"), (ys[2], "Emailed POs", "retyped, 260 a month"), (ys[3], "Won quotes", "retyped"), (ys[4], "Bills of materials", "retyped")]:
        m = mid(y); s += arrow(LX + LW, m, EX, m, "hand")
        s += txt((LX + LW + EX) / 2, m - 10, a, 13, None, "middle", "600") + txt((LX + LW + EX) / 2, m + 20, b, 12.5, C["mute"], "middle")
    y1, y2 = ys[2] - 40, ys[3] + 30
    s += box(RX, y1, RW, BH, "Accounting", "Cloud, 2019") + box(RX, y2, RW, BH, "Schedule", "Spreadsheet", "sheet")
    cx = (EX + EW + RX) / 2
    s += arrow(EX + EW, mid(y1), RX, mid(y1), "file") + txt(cx, mid(y1) - 11, "Nightly file", 13, None, "middle", "600") + txt(cx, mid(y1) + 21, "one way", 12.5, C["mute"], "middle")
    s += arrow(EX + EW, mid(y2), RX, mid(y2), "hand") + txt(cx, mid(y2) - 11, "Weekly export", 13, None, "middle", "600") + txt(cx, mid(y2) + 21, "pasted in", 12.5, C["mute"], "middle")
    # key, top right
    s += rect(408, 12, 436, 76, C["light"], 8) + txt(422, 33, "How data moves", 13, C["navy"], "start", "700")
    for x, k, t in [(422, "auto", "Automatic"), (560, "file", "Nightly file"), (704, "hand", "By hand")]:
        s += arrow(x, 62, x + 52, 62, k) + txt(x + 60, 66.5, t, 13)
    # systems with no link
    s += rect(16, 508, 828, 116, "none", 10, f'stroke="{C["grey"]}" stroke-width="1.2"') + txt(32, 533, "No link to any other system", 14, C["navy"], "start", "700")
    s += box(32, 548, 300, BH, "Payroll and HR", "Cloud", "off") + box(408, 548, 420, BH, "Powder-coat line controller", "Readings shown on screen, not saved", "off")
    return s + "</svg>"


MAP = f.figure('<div class="a3-map">' + system_map() + "</div>",
               f"Alderlight's ten systems and seven links on one page. One link is automatic, one is a nightly file (double line) and five (dashed) depend on a person. "
               "Amber boxes are spreadsheets. Two systems are not linked to anything.")

T_APP = f.table(
    ["System", "What it holds", "Main users", "Where it runs", "How data gets out today"],
    [["ERP, 2014", "Orders, item prices, inventory, bills of materials, purchasing", "Office and purchasing", "Own server", "Nightly file; report exports. Direct connection: ask supplier"],
     ["Accounting, 2019", "Ledger, payables, receivables", "Controller", "Cloud", "Receives the ERP file. Export: confirm"],
     ["CRM, 2022", "Contacts, enquiries, deals", "4 of 6 sales staff", "Cloud", "Retyped into the ERP. Export and API: confirm"],
     ["CAD", "Drawings, parts for each fixture", "Design staff", "3 desktops", "Retyped into the ERP"],
     ["Quoting spreadsheet", "Prices and quote calculations", "Sales", "Shared file", "Retyped into the ERP"],
     ["Production schedule spreadsheet", "Weekly plan by job", "Operations manager", "Shared file", "Read by people; filled by weekly paste"],
     ["Website", "Product pages, enquiry form", "Customers", "Hosted", "Enquiries go to the CRM automatically"],
     ["Microsoft 365", "Email, SharePoint files", "Office staff", "Cloud", "Purchase orders retyped from email"],
     ["Payroll and HR", "Pay and personal records", "Controller", "Cloud", "No link; leave it alone for now"],
     ["Powder-coat line controller", "Line readings on a screen", "Line operators", "On the machine", "None. Readings are not saved"]],
    f"Alderlight's application list. The last column is the one that decides whether AI can reach the data.", num_cols=[], cls="prose a3-app")

A, N, H, O = ('<span class="a3-t a3-a">Auto</span>', '<span class="a3-t a3-n">Nightly file</span>', '<span class="a3-t a3-h2">By hand</span>', '<span class="a3-o">none</span>')
T_GRID = f.table(
    ["From (down) / to (across)", "CRM", "ERP", "Accounting", "Schedule"],
    [["Website", A, O, O, O], ["CRM", "", H, O, O], ["Microsoft 365 (emailed orders)", O, H, O, O], ["Quoting spreadsheet", O, H, O, O],
     ["CAD", O, H, O, O], ["ERP", O, "", N, H]],
    "The integration grid, cut down to the systems that send or receive something. Read across: the CRM sends to the ERP by hand.", num_cols=[], cls="a3-grid",
    foot="Payroll and HR and the powder-coat line controller are left out because they neither send nor receive.")

SV = {"H": '<span class="a3-t a3-h2">3 of 3, high</span>', "M": '<span class="a3-t a3-m">1 of 3, medium</span>', "L": '<span class="a3-t a3-n">0 of 3, low</span>'}
T_GAP = f.table(
    ["Gap", "Yes answers", "Why it matters", "Next step"],
    [["No confirmed way to connect to the ERP", SV["H"].replace("3 of 3", "2 of 3"), "Orders, stock and bills of materials all sit there, on a server from 2014", "Send the supplier the questions below; confirm the version is still supported"],
     ["Emailed purchase orders retyped into the ERP", SV["H"], "52 hours a month, and 4% of orders carry an entry error", "Ask whether the ERP can import an order from outside"],
     ["Quoting depends on one spreadsheet", SV["H"], "Prices and past jobs are hard to find, which slows replies that now take 3.5 days; every won quote is then retyped", "Name an owner, protect the formulas, keep one master copy"],
     ["CRM used by 4 of 6 sales staff", SV["M"], "Two people's customer history is missing from it", "Find out why before adding any tool on top"],
     ["CAD parts retyped as bills of materials", SV["M"], "Each new design is typed twice, so errors reach purchasing", "Check whether CAD can export a parts list"],
     ["Schedule filled by a weekly paste", SV["M"], "The plan can be up to a week behind the orders", "Try a daily export first; it needs no new software"],
     ["Powder-coat readings not saved", SV["L"], "No history exists, so nothing can be learned from it", "Ask the maker what it costs to log readings"],
     ["Nightly ERP file has no failure alert", SV["L"], "A missed night may go unnoticed", "Have the controller check the date each morning"]],
    f"Alderlight's gap list, rated with the three questions above.", num_cols=[], cls="prose a3-gap")

TOOL = f"""
<section class="calc a3-calc" id="air3-calc" aria-labelledby="air3-title">
<p class="calc-t" id="air3-title">Interactive: what do your handoffs cost?</p>
<p class="calc-i">Enter one line for each place where a person reads something and types it again. The list ranks itself by monthly cost. Nothing is saved or sent.</p>
<div class="presets"><span>Load:</span><button type="button" id="air3-ex" class="on" aria-pressed="true">{CASE} example</button><button type="button" id="air3-own" aria-pressed="false">Use my own list</button></div>
<div class="ail-f a3-rate"><label for="air3-rate">Loaded office cost per hour ($)</label><input type="number" id="air3-rate" min="0" max="1000" step="1" value="38" inputmode="decimal"><span class="ail-sub">Wages plus benefits and payroll costs.</span></div>
<div id="air3-rows" class="a3-rows"></div>
<button type="button" class="ail-btn" id="air3-add">Add a handoff</button>
<p class="ail-sub a3-note" id="air3-note"></p>
<div aria-live="polite">
<div class="a3-kpis"><div class="kpi"><span class="kl">Staff hours a month</span><span class="kv" id="air3-h">209.0</span></div><div class="kpi"><span class="kl">Cost a month</span><span class="kv" id="air3-m">$10,230</span></div><div class="kpi"><span class="kl">Cost a year</span><span class="kv" id="air3-y">$122,760</span></div></div>
<p class="a3-top" id="air3-top"></p>
</div>
<p class="ail-scroll-hint">Scroll the table sideways to see every column.</p>
<div class="a3-out" tabindex="0" role="region" aria-label="Handoffs ranked by monthly cost"><table><thead><tr><th scope="col">Rank</th><th scope="col">Handoff</th><th scope="col">Hours</th><th scope="col">Labour</th><th scope="col">Errors</th><th scope="col">Total a month</th></tr></thead><tbody id="air3-out"></tbody></table></div>
<button type="button" class="ail-btn" id="air3-csv">Download the list (CSV)</button><span class="ail-copied" id="air3-msg" role="status"></span>
</section>"""

BODY = f"""
<p class="lead">Before you buy AI, draw one page that shows every system you use, how data gets from one to the next, and where a person carries it by hand. A small company can do this in two sessions of about 90 minutes. The page tells you which AI ideas can reach the data they need, which cannot yet, and which problems a simple export would fix without AI.</p>
<p>This matters now because plans are moving quickly. In Statistics Canada's third-quarter 2026 survey, 25.2% of businesses planned to use AI within 12 months, up from 14.5% a year earlier{cite('sc_plan_q3')}. A federal guide to AI for smaller firms names fragmented systems and integration trouble among the obstacles they meet{cite('ised_blue')}. You can find out which of those you have before a vendor does.</p>
<p>We use {CASE}, a fictional 45-person maker of commercial light fixtures in Vancouver, as the example. {plink(1)} gave its systems a readiness score of 2 out of 5. This part shows what sits behind that score.</p>

<h2>What the finished map looks like</h2>
<p>Start with the result, so you know what you are aiming for.</p>
{MAP}
<p>Follow one order. An enquiry arrives through the website and drops into the CRM, the customer records system, without help. After that, people do the carrying. A won quote is retyped from the spreadsheet into the ERP, the main business system that holds orders, stock and purchasing. The customer's purchase order (PO) arrives by email and is retyped too. Once a week someone exports the orders and pastes them into the schedule.</p>
<p>Dana, the owner, knew each of these steps. Seeing five hand-carried links around one 2014 server is different. It explains where the office hours go, and why an AI tool sold as easy to plug in may have nothing to plug into.</p>

<h2>How to build it in two short sessions</h2>
<p>Invite the people who do the work: someone from sales, order entry, purchasing, finance and the shop floor, plus whoever looks after IT. Managers often describe the process as designed. The people at the keyboard describe the process as it runs.</p>
<h3>Before the first session</h3>
<ol>
<li>Pull a year of software charges from the credit card and supplier ledger. Forgotten subscriptions show up here.</li>
<li>Ask your IT provider for the list of installed programs and shared folders.</li>
<li>Ask each person for one answer by email: which files or programs do you open on a normal day?</li>
</ol>
<h3>Session 1: the list (90 minutes)</h3>
<ol>
<li>Put every system on one shared sheet. Count spreadsheets that the business depends on, and machines with a screen or controller.</li>
<li>For each, write what it holds, who uses it, where it runs and who looks after it.</li>
<li>Mark how data can leave: automatic link, file export, or a person reading the screen. Write "unknown" where nobody knows.</li>
<li>Give each unknown to one person, with a date.</li>
</ol>
<h3>Session 2: the walk (90 minutes)</h3>
<ol>
<li>Take one real order from last week. Follow it from the first email to the invoice, naming each screen and file it passed through.</li>
<li>Do the same with one quote and one supplier invoice.</li>
<li>Each time data moves between systems, draw an arrow. Use one line style for automatic, one for a scheduled file and one for by hand.</li>
<li>For each hand-carried arrow, note how many a month, minutes each, and how often it goes wrong.</li>
<li>Rate the gaps while everyone is still in the room.</li>
</ol>
<p>Use a real order, because a typical one hides the exceptions. If your team has never written its steps down, our guide to <a href="essentials-of-effective-process-documentation.html">process documentation that people use</a> shows how much detail is enough.</p>

<h2>The application list: ten lines are enough</h2>
<p>An application list is a plain table of the software and connected machines your business runs on. The Canadian Centre for Cyber Security recommends an inventory for security reasons too, showing what you have, where it is and who is responsible{cite('cccs_itam')}. One list can serve both purposes.</p>
{T_APP}
<p>Two columns deserve extra care. <b>Main users</b> should say who really uses it. {CASE} pays for a CRM that two of its six sales staff do not open, so any AI that reads the CRM will miss their customers. <b>How data gets out</b> should be tested. Ask someone to run the export while you watch, then open the file.</p>
<h3>Old systems</h3>
<p>Write down the version and whether the supplier still supports it. Products past support stop receiving security updates, and the Cyber Centre treats replacement as the main answer, with isolation only a stopgap{cite('cccs_old')}. An old system is no reason to give up on AI. It is a reason to ask about connection and support before you spend money on anything that relies on it.</p>
<h3>Machines</h3>
<p>Plant equipment belongs on the list. Federal cyber guidance describes an inventory for operational technology, the computers that run equipment, as an organized and current list of systems, hardware and software{cite('cccs_ot')}. For AI, add one question: are the readings saved anywhere? Alderlight's powder-coat line shows its readings and then forgets them. A model that spots trouble needs history, so today there is nothing for it to learn from. Do not connect a machine to the office network just to collect data. Ask the maker and your IT provider how to do it safely.</p>

<h2>The integration grid: who sends what to whom</h2>
<p>An integration is any arrangement that moves data between two systems without retyping. The grid is a check on the map: list systems down the side and across the top, then fill each box. It forces you to ask about pairs nobody mentioned.</p>
{T_GRID}
<p>Most boxes say none, and that is normal. You do not need everything connected. You need the few links that your main jobs run through.</p>
<p>There are three common ways to replace a hand-carried link:</p>
<ul>
<li><b>Scheduled file.</b> One system writes a file, often CSV (a plain table that any spreadsheet opens), and the other reads it. It is simple and cheap. The data is as old as the last file.</li>
<li><b>Ready-made connector.</b> A link one of the vendors, or a connection service, already sells. Check that it carries the fields you need, in the direction you need.</li>
<li><b>API.</b> An application programming interface is a set of rules that lets one program ask another for data or tell it to do something. It is the most flexible, and someone has to build and look after it. Our plain guide to <a href="decoding-the-mysteries-of-api-architecture-a-software-designer-s-guide.html">how APIs connect business systems</a> covers the choices.</li>
</ul>
<p>Direction matters. Letting AI read from a system is usually the easier half. Letting it write into your ERP means a mistake can become a real order. A safer design shows a draft on a checking screen, and only what a person releases reaches the ERP.</p>

<h2>Shadow spreadsheets: find them, then decide</h2>
<p>A shadow spreadsheet is a file the business depends on that nobody officially runs. People build them because the main system could not do something. That makes them useful evidence, so do not scold anyone for having one.</p>
<p>Three questions bring them out:</p>
<ul>
<li>What do you open before you can answer a customer?</li>
<li>Which file would stop your work if it vanished tonight?</li>
<li>What do you email to someone every week?</li>
</ul>
<p>Treat what you find with care. One research review pooled detailed audits of 85 spreadsheets in real use, published between 1995 and 2001, and found errors in 94% of them{cite('panko')}. The sample is small and old, but the warning still applies. An AI tool that reads a price sheet with a broken formula will repeat the wrong price, neatly formatted.</p>
<p>For each file, record the owner, the purpose, where the numbers come from, who can change it and whether there is one master copy. Then choose: <b>keep</b> it and protect the formulas, <b>move</b> its job into a system you already pay for, or <b>retire</b> it. {CASE} keeps its quoting spreadsheet for now but names the sales manager as owner. If a stock spreadsheet is the one creaking, see <a href="do-we-need-a-wms-yet-when-spreadsheets-stop-scaling.html">when spreadsheets stop scaling</a>.</p>

<h2>Put a price on each handoff</h2>
<p>A handoff is any point where work passes from one system or person to another. Here we price the manual ones. The sum is short:</p>
<ul>
<li><b>Labour</b> = number a month × minutes each ÷ 60 × hourly cost.</li>
<li><b>Errors</b> = number a month × error rate × cost to fix one.</li>
</ul>
<p>For Alderlight's order entry: 260 orders × 12 minutes is 52 hours, or $1,976 at $38 an hour. At a 4% error rate, 10.4 orders a month go wrong, and at $220 each that is $2,288. The errors cost more than the typing. Together they come to $4,264 a month.</p>
{TOOL}
<p>The example shows 209 hours and $10,230 a month across the three jobs. Order entry ranks first at $4,264, quote requests second at $3,800 and supplier invoices third at $2,166. By hours alone the order would be different: quotes take 100 hours, invoices 57 and orders 52.</p>
{callout('Read these figures as a ceiling', '<p>The 50 minutes for a quote and 9 minutes for an invoice are the total time spent on each one. They include judgment, checking and questions to colleagues, as well as retyping. No tool will remove all of it. The two zero error costs mean that nobody has measured them, so do not read them as perfect work.</p>', 'warn')}
<p>If you have no error rate, take a sample: pull 50 recent records and compare each with the original document. That is enough to tell a small problem from a large one.</p>

<h2>Turn the map into a gap list</h2>
<p>A gap is anything on the map that costs you money, holds back a goal or would stop a project. Rate each one with three yes-or-no questions:</p>
<ol>
<li>Does it hold back one of this year's business priorities?</li>
<li>Does it cost time or cause errors every week?</li>
<li>Does it block an AI use you are seriously considering?</li>
</ol>
<p>Two or three yes answers make it <b>high</b>. One makes it <b>medium</b>. None makes it <b>low</b>. A quick rule like this is rough, but it keeps the discussion on the business.</p>
{T_GAP}
<p>The list gives {CASE} a sensible order of work. The first line comes before any purchase: if the ERP cannot import an order, the plan for order entry changes. The fifth and sixth lines may need only an export. The powder-coat line can wait, although logging readings early is worth pricing because history takes time to build.</p>
<p>Fixing a gap does not always mean connecting something. Before you automate a handoff, ask whether the step is needed at all, and whether the same data is being entered twice for a reason nobody remembers.</p>

<h2>What to ask your software vendors</h2>
<p>Send these questions in writing to the supplier of each system that carries a high gap. Ask for documents and a demonstration on your version.</p>
<ol>
<li>Can we export all our data ourselves, in a common format such as CSV, with field names explained?</li>
<li>Is there an API for our version? Can it create records as well as read them?</li>
<li>Is API access in our current plan? If it costs extra, how much a year?</li>
<li>Where is the documentation, and may our IT provider see it now? The federal government's own standard says API documentation has to be clear, concise and current{cite('gc_api')}. That is a fair test for a vendor too.</li>
<li>Is there a test copy where we can try a connection without touching live orders?</li>
<li>Can we create a separate account for each connection, limited to the records it needs?</li>
<li>How many requests or records a day are allowed, and what happens above the limit?</li>
<li>How long will our version be supported, and do your updates ever break connections?</li>
<li>If we leave, how do we get our data out, how long do we have and what does it cost?</li>
</ol>
<p>The last question should be settled in the contract. Cyber Centre guidance on cloud contracts advises against terms that lock you in, and tells buyers to ask about the charges and time allowed for moving data to another provider{cite('cccs_cloud')}. For the wider contract questions, see <a href="{AIL.SLUGS[9]}.html">choosing AI vendors and partners</a>.</p>
<p>Watch the wording of the answers. "We integrate with everything" is a sales line. A link to the documentation, a price and a named customer-support contact are answers. If you run Microsoft's Business Central, our <a href="business-central-integration-patterns.html">integration patterns guide</a> shows what a complete answer covers.</p>

<h2>Common questions</h2>
<h3>Do we need special mapping software?</h3>
<p>No. A shared spreadsheet for the list and a whiteboard photo for the map will do for the first version. Redraw it neatly once people agree it is right. Our <a href="../process-mapping.html">process mapping</a> page describes how we help when a team wants a second pair of eyes.</p>
<h3>Should we replace the old ERP before trying AI?</h3>
<p>Usually you should answer two smaller questions first: is it still supported, and can it accept data from outside, even as a file? If both answers are yes, a small AI project can go ahead beside it. If both are no, the ERP decision comes first, because anything you connect may have to be rebuilt.</p>
<h3>Can AI just read the screen or the files instead?</h3>
<p>Sometimes. Some tools can click through screens the way a person does. This can bridge a gap, but it can break when a screen changes, and it needs a login with real rights. Treat it as a temporary bridge and ask for an export or an API first.</p>
<h3>How do we keep the map current?</h3>
<p>Give it one owner and one trigger: no new system goes live until it is on the map. Review the page twice a year. Fifteen minutes is enough if changes were added as they happened.</p>

<h2>Key takeaways</h2>
<ul>
<li>List every system, including spreadsheets and machines, and test how data gets out of each one.</li>
<li>Draw one page that separates automatic links, scheduled files and handoffs done by people.</li>
<li>Price each handoff with volume, minutes and errors. At {CASE}, order errors cost more than the typing.</li>
<li>Rate gaps against this year's priorities. Leave the low ones alone.</li>
<li>Get export, API, cost and support answers in writing before you buy anything that depends on them.</li>
</ul>
<p><b>Next:</b> a connection only helps if the data behind it is sound. {plink(4, 'Part 4, Is Your Data Good Enough for AI?')} shows how to test it.</p>
"""

CSS = """
.air .a3-map svg{font-family:Inter,Segoe UI,Arial,sans-serif}
.air .a3-t{display:inline-block;font-size:13px;font-weight:700;border-radius:999px;padding:2px 9px;white-space:nowrap}
.air .a3-a{background:#d9f0ed;color:#0a5f59}.air .a3-n{background:#e3ebf7;color:#28518c}.air .a3-h2{background:#fbe2dc;color:#96351f}.air .a3-m{background:#fdf0d8;color:#7d4b00}
.air .a3-o{color:#5b6676;font-size:13px}
.air .a3-app td:first-child,.air .a3-grid td:first-child,.air .a3-gap td:first-child{font-weight:600}
.air .a3-rate{max-width:280px}
.air .a3-rows{display:grid;gap:10px;margin:4px 0}
.air .a3-row{border:1px solid var(--ec-line);border-radius:10px;background:#fff;padding:10px 12px;margin:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr)) auto;gap:8px 10px;align-items:end;min-width:0}
.air .a3-row .a3-nm{grid-column:1/-1}
.air .a3-row label{display:flex;flex-direction:column;gap:3px;font-size:13px;font-weight:600;min-width:0}
.air .a3-row input{font:inherit;font-weight:400;font-size:15px;width:100%;box-sizing:border-box;padding:6px 8px;border:1px solid #8a94a6;border-radius:7px;background:#fff;min-height:40px}
.air .a3-del{font:inherit;font-size:13.5px;min-height:40px;border:1px solid var(--ec-line);border-radius:7px;background:#fff;color:#96351f;padding:6px 10px;cursor:pointer}
.air .a3-note{margin:10px 0 0;min-height:1px}
.air .a3-kpis{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:16px 0 10px}
.air .a3-top{margin:0 0 10px;font-size:15px}
.air .a3-out{overflow-x:auto}
.air .a3-out table{width:100%;border-collapse:collapse;font-size:14px;background:#fff;display:table;margin:0}
.air .a3-out th{background:var(--ec-navy);color:#fff;text-align:left;padding:7px 9px;font-weight:600}
.air .a3-out td{padding:7px 9px;border-bottom:1px solid var(--ec-line)}
.air .a3-out td:nth-child(n+3),.air .a3-out th:nth-child(n+3){text-align:right;white-space:nowrap}
.air .a3-out td:nth-child(2){overflow-wrap:anywhere;min-width:9em}
.air .a3-out td:last-child{font-weight:700}
.air .a3-calc button:focus-visible,.air .a3-calc input:focus-visible,.air .a3-out:focus-visible{outline:3px solid var(--ec-navy);outline-offset:2px}
@media (max-width:760px){.air .a3-row{grid-template-columns:repeat(2,minmax(0,1fr))}.air .a3-del{grid-column:1/-1;justify-self:start}}
@media (max-width:600px){.air .a3-map svg{min-width:820px}.air .a3-map{min-width:820px}.air .a3-kpis{grid-template-columns:1fr}.air .a3-app table{min-width:760px}.air .a3-gap table{min-width:680px}}
"""

SCRIPT = r"""
var $=function(i){return document.getElementById('air3-'+i)}; if(!$('calc')) return;
var EX=[['Emailed POs typed into the ERP',260,12,4,220],['Quote requests worked up by hand',120,50,0,0],['Supplier invoices keyed by hand',380,9,0,0]];
var F=[['Handoff','text'],['Number a month','number',1000000],['Minutes each','number',10000],['Error rate (%)','number',100],['Cost per error ($)','number',1000000]];
var NOTE='Example figures. Quote and invoice minutes are total work time, so only part of them is retyping. Their error rates have not been measured, so they are entered as 0.';
var data,example=true,MAX=20;
function el(t,c,s){var e=document.createElement(t);if(c)e.className=c;if(s!=null)e.textContent=s;return e}
function num(v,mx){v=parseFloat(v);return isFinite(v)&&v>0?Math.min(v,mx):0}
function money(v){return '$'+Math.round(v).toLocaleString('en-CA')}
function hrs(v){return v.toLocaleString('en-CA',{minimumFractionDigits:1,maximumFractionDigits:1})}
function calc(){var rate=num($('rate').value,1000);
 return data.map(function(r,i){var n=num(r[1],1e6),h=n*num(r[2],1e4)/60,l=h*rate,e=n*num(r[3],100)/100*num(r[4],1e6);
  return {name:String(r[0]).trim()||'Handoff '+(i+1),n:n,m:num(r[2],1e4),p:num(r[3],100),c:num(r[4],1e6),h:h,l:l,e:e,t:l+e,used:!!String(r[0]).trim()||n>0}})
  .filter(function(r){return r.used}).sort(function(a,b){return b.t-a.t})}
function flags(){var w=[];[['rate',1000,'Hourly cost']].concat(data.reduce(function(a,_,i){return a.concat(F.slice(1).map(function(f,j){return ['r'+i+'-'+(j+1),f[2],f[0]]}))},[])).forEach(function(q){var e=$(q[0]);if(!e)return;var x=parseFloat(e.value),b=e.value!==''&&(!(x>=0)||x>q[1]);e.setAttribute('aria-invalid',b?'true':'false');if(b)w.push(q[2]+' must be 0 to '+q[1].toLocaleString('en-CA')+'. We used '+num(x,q[1]).toLocaleString('en-CA')+'.')});return w}
function show(){var R=calc(),H=0,T=0,out=$('out');out.textContent='';
 R.forEach(function(r,i){H+=r.h;T+=r.t;var tr=el('tr');[i+1,r.name,hrs(r.h),money(r.l),money(r.e),money(r.t)].forEach(function(v){tr.appendChild(el('td','',v))});out.appendChild(tr)});
 if(!R.length){var tr=el('tr'),td=el('td','','Enter a handoff above to see it ranked here.');td.colSpan=6;tr.appendChild(td);out.appendChild(tr)}
 $('h').textContent=hrs(H);$('m').textContent=money(T);$('y').textContent=money(T*12);
 $('top').textContent=T>0?'Most costly: '+R[0].name+', '+money(R[0].t)+' a month ('+Math.round(R[0].t/T*100)+'% of the total).':'';
 $('csv').disabled=!R.length;$('msg').textContent='';var w=flags();if(w.length)$('top').textContent=w[0]+' '+$('top').textContent}
function rows(){var box=$('rows');box.textContent='';
 data.forEach(function(r,i){var d=el('div','a3-row');d.setAttribute('role','group');d.setAttribute('aria-label','Handoff '+(i+1));
  F.forEach(function(f,j){var l=el('label',j?'':'a3-nm'),p=el('input');l.appendChild(el('span','',f[0]));p.type=f[1];p.id='air3-r'+i+'-'+j;
   if(j){p.min=0;p.max=f[2];p.step='any';p.inputMode='decimal'}else{p.maxLength=80;p.placeholder='From what, into what'}
   p.value=r[j];p.addEventListener('input',function(){data[i][j]=p.value;mark(false);show()});l.appendChild(p);d.appendChild(l)});
  var b=el('button','a3-del','Remove');b.type='button';b.setAttribute('aria-label','Remove handoff '+(i+1));
  b.addEventListener('click',function(){data.splice(i,1);if(!data.length)data=[blank()];mark(false);rows();show();$('r'+Math.min(i,data.length-1)+'-0').focus()});d.appendChild(b);box.appendChild(d)});
 $('add').disabled=data.length>=MAX}
function blank(){return ['','','','','']}
function mark(on){example=on;$('ex').classList.toggle('on',on);$('ex').setAttribute('aria-pressed',on);$('own').classList.toggle('on',!on);$('own').setAttribute('aria-pressed',!on);$('note').textContent=on?NOTE:'Use total minutes only if you cannot separate the retyping. Leave the error boxes at 0 if you have not measured them.'}
function load(){data=EX.map(function(r){return r.slice()});$('rate').value=38;mark(true);rows();show()}
$('ex').addEventListener('click',load);
$('own').addEventListener('click',function(){data=[blank(),blank(),blank()];mark(false);rows();show();$('r0-0').focus()});
$('add').addEventListener('click',function(){data.push(blank());mark(false);rows();show();$('r'+(data.length-1)+'-0').focus()});
$('rate').addEventListener('input',function(){mark(false);show()});
function q(v){v=String(v);if(/^[=+\-@\t\r]/.test(v))v="'"+v;return '"'+v.replace(/"/g,'""')+'"'}
$('csv').addEventListener('click',function(){var rate=num($('rate').value,1000),R=calc();if(!R.length)return;
 var L=[['Rank','Handoff','Number a month','Minutes each','Error rate (%)','Cost per error ($)','Hourly cost ($)','Hours a month','Labour a month ($)','Errors a month ($)','Total a month ($)']];
 R.forEach(function(r,i){L.push([i+1,r.name,r.n,r.m,r.p,r.c,rate,r.h.toFixed(1),r.l.toFixed(2),r.e.toFixed(2),r.t.toFixed(2)])});
 var u=URL.createObjectURL(new Blob(['\ufeff'+L.map(function(x){return x.map(q).join(',')}).join('\r\n')],{type:'text/csv;charset=utf-8'})),a=el('a');
 a.href=u;a.download='handoff-costs.csv';document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},1000);$('msg').textContent='File created.'});
load();
"""
