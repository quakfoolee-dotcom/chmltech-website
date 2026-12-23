"""AI Readiness series, Part 9 (Draft V4): from chosen use case to plan (requirements, cost ceiling and payback, test on your own documents,
one-page plan, 90-day pilot and decision, series close). Every business-case figure below is computed from the locked inputs in aircommon.py."""
import re
from aircommon import (Fig, callout, cite, plink, svg_open, txt, rect, line, C, CASE)

TITLE = "From Chosen Use Case to Plan: Requirements, Cost Ceiling and Next Steps"
DESC = ("Turn one AI use case into a plan: a requirements list, a cost ceiling, a payback check, a test on your own "
        "documents and a go, fix or stop date.")
TAGS = ["AI readiness plan", "AI requirements list", "AI payback", "AI pilot", "vendor testing", "purchase order automation", "SME AI plan"]

SRC = {
    "ms_note": ("Microsoft Learn: Transparency note and use cases for Document Intelligence",
                "https://learn.microsoft.com/en-us/legal/cognitive-services/document-intelligence/transparency-note"),
    "ms_conf": ("Microsoft Learn: Interpret and improve accuracy and confidence scores (Document Intelligence)",
                "https://learn.microsoft.com/azure/ai-services/document-intelligence/concept-accuracy-confidence"),
    "bmj_three": ("Eypasch and others: Probability of adverse events that have not yet occurred, a statistical reminder (BMJ, 1995)",
                  "https://doi.org/10.1136/bmj.311.7005.619"),
    "barchard": ("Barchard and Pace: Preventing human error, the impact of data entry methods on data accuracy and statistical results (Computers in Human Behavior, 2011; abstract)",
                 "https://online210.psych.wisc.edu/wp-content/uploads/PSY-210_Unit_Materials/PSY-210_Unit05_Materials/Barchard_abstract_CHB_2011.pdf"),
    "cccs_top10": ("Canadian Centre for Cyber Security: Top 10 artificial intelligence security actions, a primer (ITSAP.10.049)",
                   "https://www.cyber.gc.ca/en/guidance/top-10-artificial-intelligence-security-actions-primer-itsap10049"),
    "cra_ic05": ("Canada Revenue Agency: Electronic record keeping (Information Circular IC05-1R1)",
                 "https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/ic05-1/electronic-record-keeping.html"),
    "ms_2012": ("Microsoft Learn: Windows Server 2012 R2 lifecycle dates",
                "https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2012-r2"),
    "opc_proc": ("Office of the Privacy Commissioner of Canada: Guidelines for processing personal data across borders",
                 "https://www.priv.gc.ca/en/privacy-topics/airports-and-borders/gl_dab_090127/"),
}

# ---------- business case (locked inputs) ----------
ORD, M0, M1, RATE, E0, E1, ECOST, RUN, ONE, CEIL = 260, 12, 4, 38, .04, .01, 220, 450, 24_000, 40_000
HRS = ORD * (M0 - M1) / 60
TIME, ERR = HRS * RATE, ORD * (E0 - E1) * ECOST
BEN = TIME + ERR
NET, Y1 = BEN - RUN, ONE + 12 * RUN


def pay(b, one=ONE): return one / (b - RUN)
def d(v): return f"${v:,.0f}"
def mo(v): return f"{v:.1f}"


assert (round(TIME), round(ERR), round(BEN), round(NET), Y1, mo(pay(BEN)), f"{HRS:.1f}") == (1317, 1716, 3033, 2583, 29_400, "9.3", "34.7")
ONE12 = 12 * NET                                  # largest one-off cost that still pays back in 12 months
NEED_H = (ONE / 12 + RUN - ERR) / RATE            # hours that must be put to use for a 12-month payback
CASES = [("The plan: all saved hours used", BEN, ONE), ("Half the saved hours used", ERR + TIME / 2, ONE),
         ("Error savings only", ERR, ONE), ("Only half of all benefits arrive", BEN / 2, ONE), ("Time savings only", TIME, ONE),
         ("One-off cost runs 50% over", BEN, ONE * 1.5)]
assert [mo(pay(b, o)) for _, b, o in CASES] == ["9.3", "12.5", "19.0", "22.5", "27.7", "13.9"]
assert round(ONE12, -2) == 31_000 and f"{NEED_H:.1f}" == "19.3" and abs(12_000 + 4_000 + 5_000 + 3_000 - ONE) < 1
# decision table: 5 wrong in 260, 4 minutes; then the same with only 19 hours used
B5 = (E0 * ORD - 5) * ECOST
assert mo(pay(TIME + B5)) == "11.7" and mo(pay(19 * RATE + B5)) == "16.4"

f = Fig()


def head(x, y, way, col):
    p = {"r": f"{x},{y} {x-9},{y-5} {x-9},{y+5}", "u": f"{x},{y} {x-5},{y+9} {x+5},{y+9}", "d": f"{x},{y} {x-5},{y-9} {x+5},{y-9}"}[way]
    return f'<polygon points="{p}" fill="{col}"/>'


def fig_flow():
    s = svg_open(860, 330, "Order entry with an AI reader: an emailed purchase order goes to the orders mailbox, the AI reader drafts the order, "
                           "a person checks and releases it, and the ERP holds the order. Each night the ERP sends item, customer and price lists to the reader.")
    boxes = [(10, "Orders mailbox", ["PO arrives as PDF, scan,", "spreadsheet or email text"], C["light"], C["navy"]),
             (232, "AI reader", ["Reads the PO, fills a draft,", "marks what it is unsure of"], "#e3f3f1", C["teal"]),
             (454, "Person checks", ["Sees PO beside draft,", "fixes it, then releases"], "#fff4e5", "#b86f00"),
             (676, "ERP", ["Receives the released", "order through its import"], C["light"], C["navy"])]
    for x, t, ls, fl, st in boxes:
        s += rect(x, 20, 174, 96, fl, 8, f'stroke="{st}" stroke-width="1.5"') + txt(x + 87, 48, t, 16, C["navy"], "middle", "700")
        for i, l in enumerate(ls): s += txt(x + 87, 74 + i * 18, l, 12.5, C["ink"], "middle")
    for x in (184, 406, 628): s += line(x, 68, x + 39, 68, C["navy"], 2) + head(x + 48, 68, "r", C["navy"])
    # nightly lists: ERP -> reader
    s += f'<polyline points="763,116 763,176 319,176 319,125" fill="none" stroke="{C["teal"]}" stroke-width="2" stroke-linejoin="miter"/>' + head(319, 116, "u", C["teal"])
    s += txt(541, 166, "Every night: item list, customer list and prices", 13, C["teal"], "middle", "600")
    # archive
    s += line(97, 116, 97, 211, C["navy"], 2) + head(97, 220, "d", C["navy"])
    s += rect(10, 220, 174, 92, C["light"], 8, f'stroke="{C["navy"]}" stroke-width="1.5"') + txt(97, 248, "SharePoint", 16, C["navy"], "middle", "700")
    s += txt(97, 272, "Original PO is kept", 12.5, C["ink"], "middle") + txt(97, 290, "and linked to the order", 12.5, C["ink"], "middle")
    s += rect(232, 220, 618, 92, "#fff", 8, f'stroke="{C["grey"]}" stroke-width="1.5" stroke-dasharray="6 5"') + txt(252, 248, "No new connection in this pilot", 16, C["mute"], "start", "700")
    s += txt(252, 272, "Quoting spreadsheet, production schedule, CRM, CAD, website, accounting,", 13)
    s += txt(252, 292, "powder-coat line controller, payroll and HR. Fewer connections mean fewer things to break.", 13)
    return s + "</svg>"


def fig_pay():
    x0, k, y = 270, 17.5, 46
    s = svg_open(860, 330, "Payback in months for six cases: " + "; ".join(f"{n} {mo(pay(b, o))}" for n, b, o in CASES))
    for m in (0, 6, 12, 18, 24, 30):
        lim = m in (12, 24)
        s += line(x0 + m * k, 34, x0 + m * k, 298, C["red"] if m == 24 else "#b86f00" if m == 12 else C["light"], 2 if lim else 1, "6 4" if lim else "")
        s += txt(x0 + m * k, 317, f"{m}" + (" months" if m == 30 else ""), 12.5, C["mute"], "middle")
    s += txt(x0 + 12 * k, 24, "12-month limit for the plan", 13, "#8a5300", "middle", "600") + txt(x0 + 24 * k, 24, "24-month limit for hard cases", 13, "#a6402b", "middle", "600")
    for i, (n, b, o) in enumerate(CASES):
        p, yy = pay(b, o), y + i * 42
        s += txt(x0 - 12, yy + 19, n, 13.5, C["ink"], "end", "600" if i == 0 else "400")
        s += rect(x0, yy, p * k, 28, C["teal"] if i == 0 else C["blue"] if p <= 24 else "#b8472f", 3)
        s += txt(x0 + p * k - 8, yy + 19, mo(p), 14, "#fff", "end", "700")
    return s + "</svg>"


def sec(t): return ("b", [t, "", ""])


T_REQ = f.table(
    ["#", "Requirement", "How it is checked"],
    [sec("Must have"),
     ["M1", "Reads POs that arrive in email as a PDF, a scan, a spreadsheet or plain message text", "Test set"],
     ["M2", "Pulls out customer, PO number, ship-to address and required date, plus item, quantity and price on every line", "Test set, field by field"],
     ["M3", "Matches the customer's item number to ours. If two items could fit, it shows both and asks", "Test set; the item list has 496 duplicates"],
     ["M4", "Shows the original PO beside the draft and marks each field it is unsure of", "Supplier shows it on our POs"],
     ["M5", "Flags a price that differs from the ERP price, a ship-to address that differs from the customer record, and wording that looks like contract terms", "Change the price, address or terms on six old POs and run them"],
     ["M6", "Holds every order until a named person releases it", "Try to release without a check"],
     ["M7", "Catches repeats, revised POs and emails that are not orders", "Trap cases in the test set"],
     ["M8", "Records what the AI read, what a person changed, who released it and when, with a link to the original PO", "Read the log for 10 orders"],
     ["M9", "Sends released orders to the ERP through its supported import. If the link is down, orders wait and nothing is lost", "Unplug the link on purpose, on the test copy"],
     ["M10", "Staff sign in with their own work account and a second step; leavers are removed the same day", "IT provider tests it"],
     ["M11", "In writing: our data is not used to train models, where it is stored, that it is deleted when we leave and can be exported, and how soon we are told of a breach", "Contract"],
     ["M12", "Total first-year cost is at or under $40,000, everything included", "Written quote"],
     sec("Nice to have"),
     ["N1", "Drafts the order confirmation email for a person to send", "Demo"],
     ["N2", "Reads handwritten POs. If it cannot, it must say so (see X2)", "Test set, scored separately"],
     ["N3", "Weekly report of corrections by customer and by field", "Sample report"],
     ["N4", "Can read supplier invoices later, our third priority", "Written answer and price"],
     sec("Will not accept"),
     ["X1", "Any order released with no person involved, at any confidence level", "Ends the talks"],
     ["X2", "A blank or unreadable field filled with a guess and no mark", "Test set"],
     ["X3", "Staff retyping from the new tool into the ERP", "Ends the talks"],
     ["X4", "Writing straight into the ERP database, around its normal checks", "IT provider and ERP support confirm"],
     ["X5", "A supplier who will not test on our own POs before we sign", "Ends the talks"],
     ["X6", "A contract longer than one year to start, or renewal with no price limit", "Contract"]],
    f"Alderlight's requirements list for order entry from emailed purchase orders (POs). Copy the structure and change the lines.",
    num_cols=[], cls="prose air9-req")
T_REQ = re.sub(r'<tr class="total"><td class="">(.*?)</td><td class=""></td><td class=""></td></tr>', r'<tr class="total"><td colspan="3">\1</td></tr>', T_REQ)
assert T_REQ.count('colspan="3"') == 3

T_PAY = f.table(
    ["Case", "Benefit a month", "Net of $450 running cost", "Payback, months"],
    [("b" if i == 0 else "", [n, d(b), d(b - RUN), mo(pay(b, o))]) if i == 0 else [n, d(b), d(b - RUN), mo(pay(b, o))] for i, (n, b, o) in enumerate(CASES)],
    f"The same project under six assumptions. One-off cost is {d(ONE)}, except in the last row, where it is {d(ONE * 1.5)}.")

T_PLAN = f.table(
    ["Section", f"{CASE}: AI readiness plan, March to May 2027"],
    [["1. Goal", "Cut sales orders with an entry error from 4% to 1%. Free time for quoting, which supports answering quote requests within 1 business day"],
     ["2. Use case", "Order entry from emailed POs. AI reads the PO and drafts the order. A person checks and releases every one"],
     ["3. People", "Sponsor: Dana, owner. Use-case owner: operations manager. Costs and results: controller. Connection and access: outside IT provider"],
     ["4. Starting point", "260 orders a month at 12 minutes (52 hours); 10.4 with an error, at about $220 each. Readiness 16 of 30"],
     ["5. Target", "4 minutes of checking (17.3 hours) and 2.6 orders with an error"],
     ["6. Fix first", "Merge duplicates among items and customers that appear on recent orders. Agree one written way to handle changes and missing prices. Confirm the ERP import works on a test copy"],
     ["7. Systems and route", "Connect Microsoft 365 and the ERP. Leave the other eight alone. Buy the order reader; pay a developer once for the ERP link"],
     ["8. Money", f"One-off {d(ONE)}; running {d(RUN)} a month; first year {d(Y1)} against a ceiling of {d(CEIL)}. Payback {mo(pay(BEN))} months if every saved hour goes to quoting, {mo(pay(ERR))} on error savings alone"],
     ["9. Limits", "Requirements M1 to M12 met; X1 to X6 refused. Switch off the same day if an order is released unchecked or customer data goes astray"],
     ["10. Steps", "March: test on our own POs, choose, connect. April: run beside the old way. May: work through the new way and measure"],
     ["11. Decision", "End of May 2027. Dana decides go, fix or stop from the table agreed on day 1"],
     ["12. After that", "Second: quote drafting, once quote outcomes and the price sheet are fixed. Third: supplier invoice capture. Not now: the other five candidates"]],
    f"Alderlight's readiness plan. It fits on one page, and the left column is your template.", num_cols=[], cls="prose ail-page")

T_GO = f.table(
    ["Measured in the last 30 days", "Go", "Fix", "Stop"],
    [["Orders with an entry error, out of about 260", "0 to 5", "6 to 9", "10 or more (no better than today)"],
     ["Average minutes to check and release", "4 or less", "Over 4, up to 8", "Over 8"],
     ["Hours a month that moved to quoting", "19 or more", "Under 19", "Not a stop on its own; the payback row decides"],
     ["Orders released without a check", "None", "Any: switched off that day; restarted only by Dana once the cause is fixed", "It happens again"],
     ["Payback, worked out from the results above and actual costs", "12 months or less", "Over 12, up to 24", "Over 24"]],
    "The day-90 decision table, agreed before the pilot starts.", num_cols=[], cls="prose")


def num(i, label, v, step="1", mx=None, sub=""):
    return (f'<label class="ail-f" for="air9-{i}">{label}<input type="number" inputmode="decimal" id="air9-{i}" min="0" step="{step}"'
            f'{f" max={chr(34)}{mx}{chr(34)}" if mx else ""} value="{v}">{f"<span class={chr(34)}ail-sub{chr(34)}>{sub}</span>" if sub else ""}</label>')


def tx(i, label, v, n=160):
    return f'<label class="ail-f" for="air9-{i}">{label}<textarea id="air9-{i}" rows="2" maxlength="{n}">{v}</textarea></label>'


def kp(i, label): return f'<div class="kpi" id="air9-k-{i}"><span class="kl">{label}</span><span class="kv">&nbsp;</span><span class="ks"></span></div>'


TOOL = f"""<section class="calc" id="air9-tool" aria-labelledby="air9-t">
<p class="calc-t" id="air9-t">Plan builder: cost ceiling, payback and a one-page plan</p>
<p class="calc-i">It starts with Alderlight's numbers. Type over them, or start with a blank plan. Nothing you enter is saved or sent.</p>
<div class="presets"><span>Load:</span><button type="button" id="air9-ex" class="on" aria-pressed="true">{CASE} example</button><button type="button" id="air9-own" aria-pressed="false">Start my own</button></div>
<fieldset class="air9-set"><legend>1. The numbers</legend><div class="air9-g">
{num("n", "Times the task happens a month", ORD)}{num("m0", "Minutes each, today", M0, "0.5")}{num("m1", "Minutes each, with AI and checking", M1, "0.5")}
{num("rate", "Loaded cost per hour ($)", RATE, sub="Wages plus benefits and payroll costs")}{num("use", "Saved hours put to real use (%)", 100, mx=100, sub="100 is the hopeful case; try 50")}{num("e0", "Error rate today (%)", 4, "0.1", 100)}
{num("e1", "Error rate expected (%)", 1, "0.1", 100)}{num("ec", "Cost to fix one error ($)", ECOST)}{num("run", "Running cost a month ($)", RUN)}
{num("one", "One-off cost ($)", ONE, "100")}{num("ceil", "Cost ceiling, first year ($)", CEIL, "100")}{num("lim", "Longest payback you accept (months)", 12)}
</div></fieldset>
<div class="air9-k" id="air9-kpis">{kp("ben", "Benefit a month")}{kp("net", "Net benefit a month")}{kp("pay", "Payback")}{kp("y1", "First-year cost")}{kp("err", "Payback, error savings only")}{kp("half", "Payback, half the benefit")}</div>
<p class="air9-v" id="air9-v" role="status"></p>
<fieldset class="air9-set"><legend>2. The words</legend><div class="air9-g2">
{tx("co", "Company", "")}{tx("uc", "Use case, and what a person still does", "")}{tx("goal", "Business goal it supports", "")}{tx("ppl", "Sponsor and use-case owner", "")}
{tx("fix", "Fix first", "")}{tx("sys", "Systems to connect, and to leave alone", "")}{tx("must", "Top must-haves", "")}{tx("no", "Will not accept", "")}
{tx("dec", "Decision date and who decides", "")}{tx("next", "Second and third priorities", "")}
</div></fieldset>
<p class="air9-h" id="air9-ph">3. Your one-page plan</p>
<pre class="air9-plan" id="air9-plan" tabindex="0" role="region" aria-labelledby="air9-ph"></pre>
<button type="button" class="ail-btn" id="air9-copy">Copy the plan as text</button><span class="ail-copied" id="air9-msg" role="status"></span>
</section>"""

BODY = f"""
<p class="lead">A chosen use case becomes a plan when you can answer six questions in writing: what must it do, what will you refuse, what will it touch, what may it cost, how will you test it and on what date will you decide. The answers fit on one page, with a requirements list behind it. This last part writes both for {CASE}, our fictional Vancouver light-fixture maker, and gives you a builder for your own.</p>
<p>The choice is already made. Order entry from emailed purchase orders (POs) came first in {plink(6, 'Part 6')} and went through the risk check in {plink(7, 'Part 7')}. {plink(8, 'Part 8')} settled what to buy and what to have built. AI will read each PO and draft the order. A person will check and release every one.</p>

<h2>Write the full requirements before you ask for quotes</h2>
<p>{plink(8)} started with five or six must-haves to guide the search. Now write the full list. Use three groups. <b>Must have</b> means no purchase without it. <b>Nice to have</b> breaks a tie. <b>Will not accept</b> ends the talks, however good the rest is. Give every line a check, because "easy to use" cannot be tested and "shows the PO beside the draft" can. Keep must-haves to about a dozen.</p>
<p>Alderlight's operations manager, controller and an order-entry clerk wrote this list in one meeting. ERP means the system that holds orders, inventory and purchasing.</p>
{T_REQ}
<p>Three lines deserve a note.</p>
<ul>
<li><b>M6 and X1</b> say the same thing twice on purpose. Document readers give each field a confidence score, which is an estimate that the reading is right{cite('ms_conf')}. Some buyers let high scores through with no check. {CASE} will not, at least in this pilot.</li>
<li><b>M8</b> is also about records. The Canada Revenue Agency holds the business responsible for its electronic records even when a supplier stores them, and the normal period is at least six years{cite('cra_ic05')}. The six years run from the end of the last tax year the records relate to. Records must also be kept in Canada, and opening a foreign-hosted file from here does not count. You need a readable copy in Canada, or written permission from the CRA{cite('cra_ic05')}. So the original PO stays in Alderlight's own files, and the IT provider confirms that they are stored in Canada. Ask your accountant which of your documents this covers.</li>
<li><b>M11</b> puts a security agency's advice into the contract. The Canadian Centre for Cyber Security recommends clauses on data use, privacy, audit and liability, and a ban on unauthorized training with your data{cite('cccs_top10')}.</li>
</ul>

<h2>Decide what it will touch, and what it will not</h2>
<p>Each connection adds cost and one more thing that can fail. Start from the system map you drew in {plink(3, 'Part 3')} and connect only what the job needs. {CASE} needs two of its ten systems.</p>
<ul>
<li><b>Connect: Microsoft 365.</b> The POs already arrive there, and SharePoint can keep the originals.</li>
<li><b>Connect with care: the ERP</b>, on its own server since 2014. Use its supported import and nothing else.</li>
<li><b>Leave alone: the quoting spreadsheet.</b> Its price sheet needs fixing first, which belongs to the second project. Until then the tool compares prices with the ERP, and the person checks custom jobs against the quote.</li>
<li><b>Leave alone: the CRM.</b> Only 4 of 6 sales staff use it, so its customer data is partial.</li>
<li><b>Leave alone: the production schedule, CAD, website, accounting and powder-coat line controller.</b> Order entry does not need them, and accounting already gets a nightly file from the ERP.</li>
<li><b>Never for this use: payroll and HR.</b> It holds sensitive personal data that the job does not need.</li>
</ul>
{f.figure(fig_flow(), "The whole pilot on one drawing. Orders move left to right, and the ERP sends its lists back each night so the reader can match items and prices.")}
<p>Two integration questions come before any quote. First, does the ERP have a supported way to import orders, and will the vendor back it on your version? Second, what is the server running? A server from 2014 may run Windows Server 2012 R2. Regular security updates for it ended in October 2023, and the paid extension ended in October 2026{cite('ms_2012')}. If yours does, plan its replacement before you connect anything new to it, and have the IT provider isolate it from the internet and the rest of the network until then. It is a cost of the old server, so keep it on its own line and out of the AI budget.</p>

<h2>Set a cost ceiling, then try to break the business case</h2>
<p>A ceiling is the most you will spend in the first year, all in. {CASE} set $40,000. The project is expected to cost {d(ONE)} once and {d(RUN)} a month, or {d(Y1)} in year one. The one-off part, in this example, is $12,000 for the ERP connection, $5,000 for set-up and testing, $4,000 for cleaning item and customer records and building the part-number cross-reference from {plink(4)}, and $3,000 for training.</p>
<p>Here is the benefit, step by step:</p>
<ol>
<li><b>Time.</b> 260 orders fall from 12 minutes to 4. That is 52 hours down to 17.3, so 34.7 hours at $38, or <b>{d(TIME)}</b> a month.</li>
<li><b>Errors.</b> Orders with an error fall from 4% to 1%, or 10.4 to 2.6. That is 7.8 fewer at $220 each, or <b>{d(ERR)}</b> a month.</li>
<li><b>Total.</b> {d(BEN)} a month. Less {d(RUN)} to run, the net is <b>{d(NET)}</b>.</li>
<li><b>Payback.</b> {d(ONE)} divided by {d(NET)} is <b>{mo(pay(BEN))} months</b>, counted from the day the full benefit arrives. That is not the day you sign.</li>
</ol>
<p>Now the hard question. Nobody's pay drops by {d(TIME)} when a clerk saves 34.7 hours. <b>Saved hours are only money if they are used for something of value.</b> At {CASE} that means quoting: 34.7 hours is enough for about 41 more quotes a month at 50 minutes each. If the hours melt into the day, only the error savings are left.</p>
{T_PAY}
{f.figure(fig_pay(), f"Payback in months for each case, against Alderlight's two limits.")}
<p>{CASE} set two limits before looking at the answers: 12 months for the plan, and 24 months if things go badly. Error savings alone pay back in {mo(pay(ERR))} months. If only half of all benefits arrive, it takes {mo(pay(BEN / 2))}. Both are slow, and both are survivable. Time savings alone take {mo(pay(TIME))} months and fail. A 50% cost overrun pays back in 13.9 months, but it takes year one to $41,400, which is over the ceiling, so Dana would have to approve that or stop. This is mainly a project to cut errors, so run it as one.</p>
<p>Two more results are worth writing down:</p>
<ul>
<li><b>At least 19.3 of the 34.7 hours must go to useful work</b> for a 12-month payback. The sales manager agrees to that number before the start.</li>
<li><b>The ceiling is looser than the payback limit.</b> A 12-month payback allows a one-off cost of about {d(round(ONE12, -2))}. The ceiling would allow {d(CEIL - 12 * RUN)}. Obey whichever limit is lower.</li>
</ul>
<p>If your own case works only when every hour counts, shrink the project or choose another. For a fuller cost list, see <a href="budgeting-for-ai-real-cost-and-payback-for-smes.html">Budgeting for AI</a>.</p>

<h2>Send the list to suppliers on the route you chose</h2>
<p>{plink(8)} settled the route. {CASE} will buy a product that reads orders and pay a developer once to link it to the ERP. Send the requirements list to three suppliers and ask for a yes, no or "with extra cost" on each line. Ask the developer for a fixed price on M9 only, on the contract lines in {plink(8)}. Sign with neither until a product has passed the test below.</p>
<p>If no supplier can meet every must-have, go back to {plink(8)} before you relax the list. <a href="choosing-ai-vendors-and-partners-for-smes.html">Choosing AI Vendors</a> covers contract terms and lock-in.</p>

<h2>Test it on your own documents</h2>
<p>Microsoft's own notes for its document-reading service tell customers to run their own evaluation with real documents. They list scan quality, resolution, contrast and rotation among the things that change accuracy{cite('ms_note')}. A supplier's average tells you little about your faintest fax.</p>
<p>Use about 100 past POs. This is Alderlight's mix; base yours on what really arrives.</p>
<ul>
<li><b>60 ordinary typed PDFs</b> from the customers who order most.</li>
<li><b>12 scans and phone photos</b>, including a crooked one and a faint one.</li>
<li><b>8 handwritten POs</b>, or typed ones with a handwritten change.</li>
<li><b>8 orders in the email text or a spreadsheet.</b></li>
<li><b>8 long POs</b> with several pages, or with lines that ship on different dates.</li>
<li><b>4 traps:</b> a repeat, a revision, a PO with no price and an email that is not an order.</li>
</ul>
<p>Outside the 100, run one harmless PO with a hidden instruction in it, as {plink(7)} asks.</p>
<p>Then run it like this:</p>
<ol>
<li><b>Choose the POs yourself</b>, from the past three months. The supplier sees them only on test day.</li>
<li><b>Write the answer key first.</b> One person enters the right values and a second person confirms them.</li>
<li><b>Cover what the supplier does not need.</b> POs can carry names, phone numbers and prices. Agree in writing how the files are handled and deleted. Under the federal law, and the BC one, your duty to protect personal information stays with you when a supplier processes it{cite('opc_proc')}.</li>
<li><b>Run all 100 through each finalist</b>, with your item list loaded and no hand-tuning between files.</li>
<li><b>Have your own clerk check and fix the drafts</b>, with a timer running.</li>
</ol>
<h3>How to score it</h3>
<p>Count these five things. The pass marks are Alderlight's own.</p>
<ul>
<li><b>Clean orders:</b> every key field right. Pass: 51 of the 60 ordinary POs (85%).</li>
<li><b>Silent errors:</b> a wrong value with no mark on it. Pass: no more than 2 orders in 100. This number matters most, because a marked field gets a second look and a silent one may not.</li>
<li><b>Honest refusals:</b> on scans and handwriting, "I cannot read this" scores as a pass. A confident guess is a fail.</li>
<li><b>Traps:</b> all four stopped.</li>
<li><b>Minutes to check and fix:</b> the average over all 100. Pass: 4 or less. This is harder than it sounds. If 80 orders take 3 minutes and 20 awkward ones take 8, the average is exactly 4.</li>
</ul>
<p>Score ordinary and awkward POs separately. This set holds more awkward ones than a normal month might, so one blended score would mislead you.</p>
{callout('What 100 documents cannot prove', f'<p>A perfect score on 100 POs does not mean zero errors. When nothing goes wrong in a sample, a common rule puts the upper limit of the true rate, with 95% confidence, at about 3 divided by the sample size{cite("bmj_three")}. For 100 POs that is 3%. The test tells you who deserves a pilot. Only the pilot can show whether you reach 1%.</p>', 'warn')}
<p>Do not lean on the human check too hard either. In a study of 195 students, comparing typed data with the source by eye was not significantly better than no check at all, and entering it twice was far more accurate{cite('barchard')}. That is why the screen should lead the eye to doubtful fields, and why the pilot rechecks finished orders.</p>

<h2>The readiness plan on one page</h2>
<p>Everything so far now goes on one page. If a line needs a paragraph, it is not decided yet.</p>
{T_PLAN}
<p>The second-priority list matters as much as the first choice. Each project on it carries a condition. Quote drafting waits until won or lost is recorded on at least 90% of the last two years' quotes, up from 71% today, and the price sheet is right. That work needs no AI and can start now.</p>
<p>Build your own page here.</p>
{TOOL}

<h2>Run the 90 days, then decide</h2>
<ol>
<li><b>Before day 1:</b> count errors the same way you will count them later. A second person compares one past month of orders with the original POs. At three minutes each, 260 orders take 13 hours.</li>
<li><b>Before day 1:</b> have written quotes in hand, and the result of a small paid test: one order sent into a copy of the ERP. If that fails, go back to {plink(8)}.</li>
<li><b>Days 1 to 30:</b> test the finalists, choose, sign, connect to a test copy of the ERP and clean the records that recent orders use. This is the tightest month, so gather the 100 test POs and agree draft contract terms before it starts. If no product passes the test, stop here. If the connection is late, move the decision date once and write down why.</li>
<li><b>Days 31 to 60:</b> run both ways side by side. Staff key orders as usual and compare them with the AI draft. Start with typed PDFs from a few regular customers and add the harder kinds each week.</li>
<li><b>Days 61 to 90:</b> work from the AI drafts and check every one, with the two planted errors a week from {plink(7)}. Log minutes, corrections and hours moved to quoting. Then repeat the 260-order recheck, because an error on a custom fixture may not surface until it ships.</li>
<li><b>Day 90:</b> hold a one-hour meeting with the table below. Dana decides.</li>
</ol>
{T_GO}
<p><b>Go</b> needs every row in the first column. <b>Stop</b> needs only one in the last. Anything else is <b>fix</b>: one named cause, one owner and 30 more days, once. After that the choice is go or stop. Go means the tool stays in use. It does not mean the 1% goal is met, which is about 3 orders a month, so keep measuring until it is. The AI Leadership series uses a stricter rule for rolling a tool out more widely.</p>
<p>The payback row comes last for a reason. Five errors, 4 minutes and 19 hours would each pass alone. Together they give a payback of {mo(pay(19 * RATE + B5))} months, which is a fix. The five-error line is deliberate too: a process still at 4% would get there by luck only about 1 time in 20.</p>

<h2>What you now have from Parts 1 to 9</h2>
<p>If you did the work along the way, you have a folder with nine things in it: readiness scores ({plink(1)}), the type of AI that fits ({plink(2)}), a systems map ({plink(3)}), a tested data inventory ({plink(4)}), use-case cards ({plink(5)}), a ranked list ({plink(6)}), a risk check ({plink(7)}), a buy or build decision ({plink(8)}) and this plan.</p>
<p>None of these depends on one AI product. Repeat the scoring in a year and compare.</p>

<h2>Common questions</h2>
<h3>What if a supplier will not test on our documents?</h3>
<p>Offer a short agreement on confidentiality and deletion, or cover the customer names. If the answer is still no, move on. You would be the test.</p>
<h3>Can we skip the human check once accuracy is high?</h3>
<p>Not in the pilot. Later, you could consider it for one narrow group, such as repeat typed orders from one customer, after months of logged results. <a href="managing-a-hybrid-team-of-people-and-ai-agents.html">Managing a hybrid team</a>, in the AI Leadership series, shows a company that took that step. Treat it as a new decision with its own risk check.</p>
<h3>Do we need outside help?</h3>
<p>You can write the list and the plan yourselves. Help is most useful for the ERP connection and for a neutral reading of the test results. <a href="../contact.html">Chmltech</a> can assist with either. We also build AI systems, so whoever builds your link, us included, should not be the one who judges the test.</p>

<h2>Key takeaways</h2>
<ul>
<li>Write must have, nice to have and will not accept before you ask for quotes, with a check beside every line.</li>
<li>Connect only the systems the job needs, and say which ones you are leaving alone.</li>
<li>Count saved hours only if they have somewhere to go. Alderlight's payback is {mo(pay(BEN))} months on plan and {mo(pay(ERR))} on error savings alone.</li>
<li>Test with about 100 of your own documents, include the ugly ones and count silent errors first.</li>
<li>Agree the go, fix or stop table on day 1 and hold the meeting on day 90.</li>
</ul>
<p><b>Where to go now:</b> this is the end of the series. Before your pilot starts, read <a href="measuring-ai-kpis-and-the-90-day-review.html">Measuring AI: KPIs and the 90-Day Review</a> in the AI Leadership series to set up the numbers you will bring to that meeting.</p>
"""

SCRIPT = r"""
var root=document.getElementById('air9-tool'); if(!root) return;
function $(i){return document.getElementById('air9-'+i)}
var NUM=['n','m0','m1','rate','use','e0','e1','ec','run','one','ceil','lim'], TXT=['co','uc','goal','ppl','fix','sys','must','no','dec','next'];
var EX={n:260,m0:12,m1:4,rate:38,use:100,e0:4,e1:1,ec:220,run:450,one:24000,ceil:40000,lim:12,
 co:'Alderlight Fixtures (fictional example)',uc:'Order entry from emailed POs. AI drafts the order; a person checks and releases every one.',
 goal:'Cut orders with an entry error from 4% to 1%; free time to answer quotes within 1 business day.',ppl:'Dana (owner); operations manager.',
 fix:'Merge duplicate items and customers on recent orders; agree how to handle changes and missing prices.',
 sys:'Connect Microsoft 365 and the ERP. Leave the other eight alone.',must:'PO shown beside the draft; doubtful fields marked; released through the ERP import; full log.',
 no:'Release without a person; unmarked guesses; retyping into the ERP; no test on our own POs.',dec:'End of May 2027. Dana decides go, fix or stop.',
 next:'Quote drafting, after quote outcomes and the price sheet are fixed. Then supplier invoice capture.'};
function g(i){var e=$(i),v=parseFloat(e.value);if(!isFinite(v)||v<0)v=0;if(e.max&&v>+e.max)v=+e.max;return v}
function okv(i){var e=$(i),x=e.value.trim(),v=parseFloat(x);return x!==''&&isFinite(v)&&v>=0&&(!e.max||v<=+e.max)}
function lab(i){var l=root.querySelector('label[for="air9-'+i+'"]');return l?l.firstChild.textContent.trim().toLowerCase():i}
function money(v){var r=Math.round(v);return (r<0?'-':'')+'$'+Math.abs(r).toLocaleString('en-CA')}
function mon(p){return p===null?'None':p>120?'Over 10 years':p.toFixed(1)+' months'}
function pay(one,net){return net>0?one/net:null}
function kpi(i,v,s,c){var k=$('k-'+i);k.className='kpi '+(c||'');k.children[1].textContent=v;k.children[2].textContent=s||''}
function t(i){return $(i).value.trim().replace(/\s+/g,' ')||'(to fill in)'}
function draw(){
 $('msg').textContent='';
 var n=g('n'),hrs=n*(g('m0')-g('m1'))/60,time=hrs*g('rate')*(hrs>0?g('use')/100:1),err=n*(g('e0')-g('e1'))/100*g('ec'),
  ben=time+err,run=g('run'),one=g('one'),net=ben-run,y1=one+12*run,ceil=g('ceil'),lim=g('lim'),
  p=pay(one,net),pe=pay(one,err-run),ph=pay(one,ben/2-run),bad=NUM.filter(function(i){return !okv(i)}),ready=!bad.length&&n>0&&one+run>0&&lim>0&&ceil>0,over=y1>ceil,rd=function(q){return Math.round(q*10)/10},late=p===null||rd(p)>lim,v,c;
 NUM.forEach(function(i){$(i).setAttribute('aria-invalid',$(i).value.trim()!==''&&!okv(i)?'true':'false')});
 function col(q,l){return q===null||rd(q)>l?'bad':'good'}
 if(!ready){['ben','net','pay','y1','err','half'].forEach(function(k){kpi(k,'–','')});
  v=bad.length?'No result yet. Check these boxes: '+bad.map(lab).join('; ')+'. Each needs a number of 0 or more, and shares cannot pass 100%. Type 0 only if it really is zero.':'The monthly count, the costs, the ceiling and the payback limit must be above zero.';c='';}
 else{
  kpi('ben',money(ben),money(time)+' time + '+money(err)+' errors');kpi('net',money(net),'after '+money(run)+' running cost',net>0?'good':'bad');
  kpi('pay',mon(p),'limit '+lim+' months',col(p,lim));kpi('y1',money(y1),'ceiling '+money(ceil),over?'bad':'good');
  kpi('err',mon(pe),'if no saved hour is used; limit '+2*lim,col(pe,2*lim));kpi('half',mon(ph),'if all goes half as well; limit '+2*lim,col(ph,2*lim));
  if(over&&late){v='Not yet. It is over the ceiling and '+(p===null?'never pays back':'too slow to pay back')+'. Shrink it or choose another use case.';c='bad'}
  else if(over){v='Over the ceiling by '+money(y1-ceil)+'. Cut the scope or the price before you go on.';c='bad'}
  else if(late){v=p===null?'No payback: the benefit does not cover the running cost.':'Too slow: '+mon(p)+' against your limit of '+lim+'. Cut the one-off cost to '+money(lim*net)+' or less, or find more benefit.';c='bad'}
  else if(col(pe,2*lim)==='bad'||col(ph,2*lim)==='bad'){v='Passes on plan, but weak if things go badly: a hard case '+(pe===null||ph===null?'never pays back':'takes over '+(2*lim)+' months, twice your limit')+'. Agree where the saved hours go before you spend.';c='mid'}
  else{v='Passes your ceiling and payback limit. Both hard cases stay within '+(2*lim)+' months, twice your limit. Next: test on your own documents.';c='good'}
 }
 $('v').textContent=v;$('v').className='air9-v '+c;
 var L=['AI READINESS PLAN','Company: '+t('co'),'','1. Goal: '+t('goal'),'2. Use case: '+t('uc'),'3. People: '+t('ppl')];
 function z(i){return okv(i)?String(g(i)):'(to fill in)'}
 L.push('4. Starting point: '+z('n')+' a month at '+z('m0')+' minutes each; '+z('e0')+'% with an error');
 L.push('5. Target: '+z('m1')+' minutes each; '+z('e1')+'% with an error');
 L.push('6. Fix first: '+t('fix'),'7. Systems: '+t('sys'));
 if(ready){L.push('8. Money: one-off '+money(one)+'; running '+money(run)+' a month; first year '+money(y1)+' against a ceiling of '+money(ceil));
  L.push('   Benefit '+money(ben)+' a month with '+g('use')+'% of saved hours used; net '+money(net)+'; payback '+mon(p).toLowerCase()+' (limit '+lim+')');
  L.push('   Hard cases: errors only '+mon(pe).toLowerCase()+'; half the benefit '+mon(ph).toLowerCase());L.push('   Check: '+v);}
 else L.push('8. Money: (to fill in)');
 L.push('9. Must have: '+t('must'),'   Will not accept: '+t('no'));
 L.push('10. Steps: days 1 to 30 test and connect; days 31 to 60 run side by side; days 61 to 90 use it, check everything and measure');
 L.push('11. Decision: '+t('dec'),'12. After that: '+t('next'));
 $('plan').textContent=L.join('\n');
}
function load(own){NUM.concat(TXT).forEach(function(i){$(i).value=own?(i==='use'?50:i==='lim'?12:''):EX[i]});
 [['ex',!own],['own',own]].forEach(function(b){$(b[0]).classList.toggle('on',b[1]);$(b[0]).setAttribute('aria-pressed',b[1])});draw();if(own)$('n').focus()}
root.addEventListener('input',function(){['ex','own'].forEach(function(b){$(b).classList.remove('on');$(b).setAttribute('aria-pressed','false')});draw()});
$('ex').addEventListener('click',function(){load(false)});$('own').addEventListener('click',function(){load(true)});
$('copy').addEventListener('click',function(){var m=$('msg'),s=$('plan').textContent;
 function pick(){var r=document.createRange(),w=window.getSelection();r.selectNodeContents($('plan'));w.removeAllRanges();w.addRange(r);var ok=false;try{ok=document.execCommand('copy')}catch(e){}
  m.textContent=ok?'Copied.':'Selected. Press Ctrl+C or Command+C to copy.'}
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(s).then(function(){m.textContent='Copied.'},pick);else pick()});
load(false);
"""

CSS = """
.air .air9-set{border:0;padding:0;margin:0 0 6px;min-width:0}
.air .air9-set legend,.air .air9-h{font-weight:700;color:var(--ec-navy);font-size:16.5px;margin:0 0 10px;padding:0}
.air .air9-h{margin-top:8px}
.air .air9-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px 16px;align-items:start}
.air .air9-g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2px 16px}
.air .air9-g input,.air .air9-g2 textarea{width:100%;box-sizing:border-box}
.air .air9-g2 textarea{font:inherit;font-weight:400;font-size:14.5px;padding:7px 9px;border:1px solid var(--ec-line);border-radius:8px;background:#fff;resize:vertical}
.air .air9-k{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:6px 0 12px}
.air .air9-v{border-radius:10px;padding:11px 15px;margin:0 0 18px;font-weight:600;font-size:15px;background:#f2f5fa;border:1px solid #d5deea}
.air .air9-v.good{background:#eef8f7;border-color:#bfe3df;color:#0a5f59}.air .air9-v.mid{background:#fff6ec;border-color:#f3d4a8;color:#8a5300}.air .air9-v.bad{background:#fdecea;border-color:#f0c4ba;color:#a2382a}
.air .air9-plan{white-space:pre-wrap;overflow-wrap:anywhere;background:#fff;color:var(--ec-ink);border:1px solid var(--ec-line);border-radius:10px;padding:16px 18px;margin:0;font-family:inherit;font-size:14.5px;line-height:1.55}
.air .air9-req td:first-child{white-space:nowrap;font-weight:600}
.air .air9-req td:nth-child(3){width:30%}
.air #air9-tool :focus-visible{outline:2px solid var(--ec-navy);outline-offset:2px}
@media (max-width:700px){.air .air9-g,.air .air9-k{grid-template-columns:repeat(2,minmax(0,1fr))}.air .air9-g2{grid-template-columns:1fr}
 .air .air9-k .kv{font-size:19px}.air .air9-g .ail-f{height:100%;justify-content:flex-end}
 .air .tbl.prose.air9-req td:first-child:not(.num){min-width:0}.air .tbl.prose.air9-req td:nth-child(3){min-width:8em}}
"""
