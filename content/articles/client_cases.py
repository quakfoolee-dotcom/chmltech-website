"""Consulting case series for Insights, December 2026 (V5.118; case 2 in V5.121).

Composite case studies drawn from Quak Foo Lee's consulting work. Each case combines patterns seen across several
engagements in one kind of business; the company, its figures and some details are changed, so no client can be
identified and no single client's data is published. Every case says so at the top. The cases are told through
Chmltech's own five-step method (map, diagnose, choose, design, roadmap), with before and after process maps.
The "after" map is always labelled as an illustration of the target, never as a measured result.

1  Made-to-order apparel maker: every order typed twice   (Process Improvement, Digital Technology)
2  Branded merchandise distributor: connect or consolidate  (Process Improvement, Digital Technology)

To add a case, write its function, add it to ARTICLES and TITLES, then run:
    python3 content/articles/client_cases.py
    python3 content/gen/add_article.py <slug>      (for each case)
    python3 content/gen/series_labels.py ; python3 content/gen/insights_finder.py . ; python3 content/gen/seo_pass.py .
    python3 content/articles/client_cases.py --svg  (writes the standalone swim lane SVGs for PNG export)
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from feed_articles import svg, fig, txt, NAVY, BLUE, GREEN, GREEND, ORANGE, RED, MUTED, LINE, PALE

DATE = "2026-12-05"
SERIES = "Consulting case series"
CSS = '<link rel="stylesheet" href="../assets/css/oee.css"><link rel="stylesheet" href="../assets/css/client-case.css">'

S_APPAREL = "consulting-case-study-mapping-order-to-cash-at-a-made-to-order-apparel-maker"
TITLES = {S_APPAREL: "Consulting Case Study: Mapping Order-to-Cash at a Made-to-Order Apparel Maker"}

# Swim lane colours: manual step, manual step with a pain point, automated step, customer step.
MANF, MANS = "#F4F7FA", "#9AB0C8"
PAINF, PAINS = "#FBEDED", RED
AUTOF, AUTOS = "#E4F1D3", GREEND
CUSTF, CUSTS = "#FFF7E8", ORANGE
AH = 8                                                  # arrowhead length


def head_down(x, y, col=NAVY):
    """Arrowhead pointing down with its tip at (x, y). The connector ends at the midpoint of its flat top."""
    return f'<polygon points="{x - 5},{y - AH} {x + 5},{y - AH} {x},{y}" fill="{col}"/>'


def head_right(x, y, col=NAVY):
    return f'<polygon points="{x - AH},{y - 5} {x - AH},{y + 5} {x},{y}" fill="{col}"/>'


def swimlane(lanes, steps, waits, label, standalone=False, title=None):
    """Vertical swim lane: lanes are columns, steps run down the page, one step per row.

    steps: (lane, [line1, line2], kind, badge) with kind in man/pain/auto/cust; badge is a pain-point number or "".
    waits: row indexes whose outgoing arrow waits on the customer (drawn dashed, last run into the head solid).
    Every arrow leaves the bottom face of one box at its centre and enters the top face of the next at its centre,
    with right-angle elbows in the gap between the rows, so no head sits on a corner and no two legs overlap."""
    G, HH, PITCH, BH = 46, 46, 84, 44
    LW = 760 / len(lanes); BW = min(LW - 16, 120)                     # both maps 808 wide, so they print at one scale
    Y0 = HH + 16 + (34 if title else 0)
    TOP = 34 if title else 0
    W = G + LW * len(lanes) + 2
    H = Y0 + PITCH * len(steps) + 40
    s = f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fff"/>' if standalone else ""
    if title:
        s += txt(4, 22, title, "start", NAVY, 16, True)
    for i, nm in enumerate(lanes):
        x = G + i * LW
        s += f'<rect x="{x}" y="{TOP}" width="{LW}" height="{H - TOP - 34}" fill="{"#F7F9FB" if i % 2 == 0 else "#fff"}" stroke="{LINE}"/>'
        auto = nm[0].startswith(("Integration", "Business"))
        s += f'<rect x="{x}" y="{TOP}" width="{LW}" height="{HH}" fill="{AUTOF if auto else PALE}" stroke="{AUTOS if auto else "#9AB0C8"}"/>'
        for j, ln in enumerate(nm):
            s += txt(x + LW / 2, TOP + HH / 2 + 4.5 + (j - (len(nm) - 1) / 2) * 15, ln, "middle", NAVY, 12.5, True)
    s += txt(G - 8, TOP + HH / 2 + 4.5, "Step", "end", MUTED, 11.5, True)
    cx = lambda r: G + steps[r][0] * LW + LW / 2
    top = lambda r: Y0 + r * PITCH
    fills = {"man": (MANF, MANS), "pain": (PAINF, PAINS), "auto": (AUTOF, AUTOS), "cust": (CUSTF, CUSTS)}
    for r, (ln, lines, kind, badge) in enumerate(steps):
        f, st = fills[kind]
        x0 = cx(r) - BW / 2
        s += f'<rect x="{x0}" y="{top(r)}" width="{BW}" height="{BH}" rx="7" fill="{f}" stroke="{st}" stroke-width="1.4"/>'
        for j, t in enumerate(lines):
            s += txt(cx(r), top(r) + BH / 2 + 4 + (j - (len(lines) - 1) / 2) * 14, t, "middle", NAVY, 11.5, j == 0)
        s += txt(G - 8, top(r) + BH / 2 + 4.3, str(r + 1), "end", MUTED, 12, True)
        if badge:
            bx, by = x0 + BW - 10, top(r)
            s += f'<circle cx="{bx}" cy="{by}" r="9" fill="{RED}"/>' + txt(bx, by + 4, str(badge), "middle", "#fff", 11, True)
        if kind == "auto":
            bx, by = x0 + BW - 20, top(r)
            s += f'<rect x="{bx - 17}" y="{by - 8}" width="34" height="16" rx="8" fill="{GREEND}"/>' + txt(bx, by + 4, "Auto", "middle", "#fff", 10, True)
    for r in range(len(steps) - 1):
        x1, x2, y1, y2 = cx(r), cx(r + 1), top(r) + BH, top(r + 1)
        dash = ' stroke-dasharray="5 4"' if r in waits else ""
        st = f'fill="none" stroke="{NAVY}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"'
        if x1 == x2:
            if dash:
                s += f'<path d="M{x1},{y1} V{y2 - AH - 6}" {st}{dash}/><path d="M{x2},{y2 - AH - 6} V{y2 - AH}" {st}/>'
            else:
                s += f'<path d="M{x1},{y1} V{y2 - AH}" {st}/>'
        else:
            # True right angles; the elbow runs 12 px below the box, leaving a 20 px straight leg into the head.
            ym = y1 + 12
            s += (f'<path d="M{x1},{y1} V{ym} H{x2} V{ym + 6}" {st}{dash}/>'
                  f'<path d="M{x2},{ym + 6} V{y2 - AH}" {st}/>')
        s += head_down(x2, y2)
    # legend
    ly = H - 12; lx = 4
    items = [("cust", "Customer"), ("man", "Manual step"), ("pain", "Manual step with a pain point"), ("auto", "Automated step")]
    for key, name in items:
        if key == "pain" and not any(k == "pain" for _, _, k, _ in steps): continue
        if key == "auto" and not any(k == "auto" for _, _, k, _ in steps): continue
        f, st = fills[key]
        s += f'<rect x="{lx}" y="{ly - 11}" width="14" height="14" rx="3" fill="{f}" stroke="{st}" stroke-width="1.3"/>' + txt(lx + 20, ly, name, "start", MUTED, 11.5)
        lx += 34 + len(name) * 6.1
    if waits:
        s += (f'<path d="M{lx},{ly - 4} H{lx + 14}" stroke="{NAVY}" stroke-width="1.6" stroke-dasharray="5 4"/>'
              f'<path d="M{lx + 14},{ly - 4} H{lx + 22}" stroke="{NAVY}" stroke-width="1.6"/>' + head_right(lx + 30, ly - 4)
              + txt(lx + 36, ly, "Waiting on the customer", "start", MUTED, 11.5))
    return svg(label, W, H, s, 640)


LANES_BEFORE = [["Customer"], ["Sales and", "customer service"], ["Accounting"], ["Production"], ["Shipping"]]
STEPS_BEFORE = [
    (0, ["Sends the order", "email, phone, file"], "cust", ""),
    (1, ["Collects details", "keys into sheet"], "pain", 1),
    (1, ["Keys order again", "into accounting"], "pain", 2),
    (1, ["Artwork sign-off", "by email"], "pain", 3),
    (0, ["Approves artwork", "pays deposit"], "cust", ""),
    (1, ["Prints job ticket", "walks it to floor"], "pain", 4),
    (3, ["Cut, print,", "transfer"], "man", ""),
    (3, ["Sew, finish, pack", "tally kept by hand"], "pain", 5),
    (2, ["Emails invoice", "chases payment"], "pain", 6),
    (0, ["Pays balance", "card or transfer"], "cust", ""),
    (2, ["Matches payment", "by hand"], "pain", 7),
    (4, ["Prints label", "ships order"], "man", ""),
]
WAITS_BEFORE = {3, 8}

LANES_AFTER = [["Customer"], ["Integration", "platform"], ["Sales and", "customer service"], ["Accounting"], ["Production"], ["Shipping"]]
STEPS_AFTER = [
    (0, ["Orders online", "store or order form"], "cust", ""),
    (1, ["Creates the job", "confirms order"], "auto", ""),
    (1, ["Deposit invoice", "with a pay link"], "auto", ""),
    (2, ["Sends proof from", "the job record"], "man", ""),
    (0, ["Approves proof", "pays by link"], "cust", ""),
    (1, ["Posts deposit", "releases the job"], "auto", ""),
    (4, ["Cut, print,", "transfer"], "man", ""),
    (4, ["Sew, finish,", "pack"], "man", ""),
    (1, ["Updates stock,", "final invoice"], "auto", ""),
    (0, ["Pays balance", "by link"], "cust", ""),
    (1, ["Posts payment", "to accounting"], "auto", ""),
    (3, ["Reviews postings", "exceptions only"], "man", ""),
    (5, ["Label from order", "data, ships"], "man", ""),
]
WAITS_AFTER = {3, 8}


def fig_before(standalone=False):
    return swimlane(LANES_BEFORE, STEPS_BEFORE, WAITS_BEFORE,
                    "Swim lane map of the order-to-cash process before the project, with five lanes: customer, sales and customer service, "
                    "accounting, production and shipping. Twelve steps. Seven are manual steps with a pain point: customer service keys the order into the "
                    "production sheet and again into accounting, artwork is signed off by email, a paper ticket is walked to the floor, "
                    "output is counted by hand, invoices are emailed and chased, and payments are matched by hand.",
                    standalone, "Before: order-to-cash as mapped with the team" if standalone else None)


def fig_after(standalone=False):
    return swimlane(LANES_AFTER, STEPS_AFTER, WAITS_AFTER,
                    "Illustrative swim lane map of the target order-to-cash process after Phases 1 and 2, with six lanes: customer, integration platform, sales and "
                    "customer service, accounting, production and shipping. Thirteen steps. The customer enters the order once online; the "
                    "integration platform creates the job, the deposit invoice, the release, the stock update and final invoice, and the payment posting. "
                    "Staff send the proof, run production, review accounting postings and ship.",
                    standalone, "After (illustrative): target order-to-cash once Phases 1 and 2 are in place" if standalone else None)


def fig_channels():
    """Three ways in, one manual bottleneck. Lines from each channel meet on one bus; one arrow enters the target."""
    W, H = 760, 214
    ch = [("Dealers and teams (B2B)", "Email with a PO", "about 60%"),
          ("Private-label partners", "Order file, artwork", "about 30%"),
          ("Consumers (B2C)", "Phone or email", "about 10%")]
    s = ""
    BX, BW, BH, BUS = 4, 226, 54, 262
    ys = [10, 80, 150]
    for (t, sub, share), y in zip(ch, ys):
        s += f'<rect x="{BX}" y="{y}" width="{BW}" height="{BH}" rx="8" fill="{CUSTF}" stroke="{CUSTS}" stroke-width="1.3"/>'
        s += txt(BX + 12, y + 21, t, "start", NAVY, 12.5, True) + txt(BX + 12, y + 39, f"{sub} · {share}", "start", MUTED, 11.5)
        s += f'<path d="M{BX + BW},{y + BH / 2} H{BUS}" fill="none" stroke="{NAVY}" stroke-width="1.6"/>'
    s += f'<path d="M{BUS},{ys[0] + BH / 2} V{ys[2] + BH / 2}" fill="none" stroke="{NAVY}" stroke-width="1.6"/>'
    TX, TW, TY, TH = 300, 210, 72, 70
    my = ys[1] + BH / 2
    s += f'<path d="M{BUS},{my} H{TX - AH}" fill="none" stroke="{NAVY}" stroke-width="1.6"/>' + head_right(TX, my)
    s += f'<rect x="{TX}" y="{TY}" width="{TW}" height="{TH}" rx="8" fill="{PAINF}" stroke="{PAINS}" stroke-width="1.4"/>'
    for j, t in enumerate(["Service keys every order", "into the production sheet,", "then again into accounting"]):
        s += txt(TX + TW / 2, TY + 22 + j * 16, t, "middle", NAVY, 12, j == 0)
    NX, NW = 550, 206
    s += f'<path d="M{TX + TW},{my} H{NX - AH}" fill="none" stroke="{NAVY}" stroke-width="1.6"/>' + head_right(NX, my)
    s += f'<rect x="{NX}" y="{TY}" width="{NW}" height="{TH}" rx="8" fill="{MANF}" stroke="{MANS}" stroke-width="1.3"/>'
    for j, t in enumerate(["Proofs, deposit, paper", "ticket, production,", "invoice and payment"]):
        s += txt(NX + NW / 2, TY + 22 + j * 16, t, "middle", NAVY, 12, j == 0)
    return svg("Diagram: three sales channels, dealers and teams with about 60 percent of sales, private-label partners with about 30 percent and "
               "consumers with about 10 percent, all lead into one manual step where staff key every order into the production sheet and again into "
               "accounting, before proofs, deposit, paper ticket, production, invoice and payment.", W, H, s, 600)


MONTHS = 12
PHASES = [("Phase 1 · Pilot", 1, 3, BLUE, "One channel"),
          ("Phase 2 · Extend", 4, 8, GREEND, "All channels, stock, accounting"),
          ("Phase 3 · Improve", 9, 12, ORANGE, "Reporting, refinements")]


def fig_roadmap(phases=None, months=None, alt=None):
    phases = phases or PHASES; months = months or MONTHS
    W, L, R, ROW = 760, 170, 12, 46
    H = 18 + ROW * len(phases) + 40
    px = lambda m: L + (W - L - R) * (m - 1) / months
    s = ""
    for m in range(1, months + 2):
        s += f'<line x1="{px(m):.1f}" y1="8" x2="{px(m):.1f}" y2="{14 + ROW * len(phases)}" stroke="{LINE}"/>'
        if m <= months:
            s += txt((px(m) + px(m + 1)) / 2, 32 + ROW * len(phases), f"M{m}", "middle", MUTED, 11)
    for i, (n, a, b, col, what) in enumerate(phases):
        y = 14 + i * ROW
        s += txt(L - 10, y + 20, n, "end", NAVY, 12.5, True)
        s += f'<rect x="{px(a):.1f}" y="{y + 4}" width="{px(b + 1) - px(a):.1f}" height="26" rx="5" fill="{col}"/>'
        s += txt(px(a) + 9, y + 21, what, "start", "#fff", 11.5, True)
    return svg(alt or ("Roadmap over 12 months: Phase 1 pilot on one channel in months 1 to 3, Phase 2 extend to all channels, stock and "
               "accounting in months 4 to 8, Phase 3 improve reporting in months 9 to 12."), W, H, s, 600)


def table(head, rows, cap=None, cls=""):
    t = f'<p class="oee-cap">{cap}</p>\n' if cap else ""
    t += f'<table{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>\n<tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr>\n"
    t += "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>\n" for r in rows)
    return t + "</table>\n"


def count(steps, kinds): return sum(1 for _, _, k, _ in steps if k in kinds)


def link(url, text): return f'<a href="{url}" rel="noopener" target="_blank">{text}</a>'


def apparel():
    n_admin_before = sum(1 for ln, _, k, _ in STEPS_BEFORE if k in ("man", "pain") and ln in (1, 2))
    n_admin_after = sum(1 for ln, _, k, _ in STEPS_AFTER if k == "man" and ln in (2, 3))
    n_auto_after = count(STEPS_AFTER, {"auto"})
    n_pain = count(STEPS_BEFORE, {"pain"})
    glance = (
        '<div class="cc-glance"><div><span>Company</span>Made-to-order team and corporate apparel (composite case)</div>'
        '<div><span>Size</span>About $1.5 million in sales; goal of $6 million in three years</div>'
        '<div><span>Work</span>Process and technology review, about three weeks</div>'
        '<div><span>Focus</span>The order-to-cash process across three sales channels</div>'
        '<div><span>Delivered</span>Process maps by channel, a stage-by-stage diagnosis, a software shortlist, a target process, '
        'a 12-month roadmap with budgets and measures</div></div>')
    method = table(["Step", "What it does", "Output"], [
        ["1. Map", "Walk the process with the people who run it, one step at a time: who, what tool, what goes wrong", "Current-state swim lane with numbered pain points"],
        ["2. Diagnose", "Grade each stage of the process on speed, accuracy and visibility", "A stage-by-stage scorecard and the two or three stages to fix first"],
        ["3. Choose", "Shortlist software for those stages and test it against how the business will live with it", "Options table and one option to prove in a pilot"],
        ["4. Design", "Redraw the process with the chosen tools", "Target swim lane and a before-and-after count"],
        ["5. Roadmap", "Phase the work, price it, and pick the measures", "Phased plan, budget and measures"],
    ], "Table 1. The five-step method used in this case", "cc-method")
    pains = table(["#", "Pain point on the map", "What it costs"], [
        ["1", "Customer service collects order details by email or phone and keys them into the production sheet", "Staff time on every order; size and style errors start here"],
        ["2", "Customer service keys the same order again into the accounting system", "Double entry; the two records can disagree"],
        ["3", "Artwork approval and sign-off run by email", "The order waits; approval status sits in inboxes"],
        ["4", "A printed job ticket is walked to the production floor", "No digital record of release; changes after release are easy to miss"],
        ["5", "Finished output is tallied by hand at the end of the line", "No live view of progress against the schedule"],
        ["6", "The final invoice is emailed and payment followed up by hand", "Slower cash; admin time"],
        ["7", "Payments are matched to invoices by hand", "Month-end effort; late view of who has paid"],
    ], "Table 2. The seven pain points (numbers match the red markers in Figure 2)")
    stages = table(["Stage of order-to-cash", "Speed", "Accuracy", "Visibility", "Fix first?"], [
        ["Order capture", "Slow", "Weak", "Weak", "<strong>Yes</strong>"],
        ["Artwork approval", "Slow", "Good", "Weak", "<strong>Yes</strong>"],
        ["Release to production", "Fair", "Fair", "Weak", "With capture"],
        ["Production", "Good", "Good", "Weak", "Later"],
        ["Invoicing and payment", "Slow", "Fair", "Weak", "<strong>Yes</strong>"],
        ["Reporting", "Slow", "Fair", "Weak", "Later"],
    ], "Table 3. Diagnosis: each stage graded on speed, accuracy and visibility", "cc-ready")
    opts = table(["", "Make", "Zapier", "Odoo"], [
        ["Type", "Integration platform", "Integration platform", "All-in-one ERP"],
        ["Website", link("https://www.make.com/en/pricing", "make.com"), link("https://zapier.com/pricing", "zapier.com"), link("https://www.odoo.com/pricing", "odoo.com")],
        ["List price, checked December 2026",
         "Free: 1,000 credits a month. At 10,000 credits a month: Core US$12 billed yearly (US$16 monthly); Pro US$21 and Teams US$38 billed yearly",
         "Free: 100 tasks a month. Professional from US$19.99 a month billed yearly (US$29.99 monthly) for 750 tasks; Team from US$69 for 2,000 tasks",
         "One app free. Standard US$24.90 per user a month in year one, billed yearly, then US$31.10; Custom US$49, then US$61. Success Packs (implementation hours) from about US$580 for 4 hours"],
        ["Cost at this volume (about 250 orders a month, 5 to 8 steps each)", "Low; one plan covers it with room to grow", "Moderate; multi-step flows use tasks quickly", "Highest; priced per user, plus implementation"],
        ["Set-up effort", "Days to weeks per flow", "Hours to days per flow", "Months, with a partner"],
        ["If it stops working", "Orders wait in a queue; the old manual route still works", "Same as Make", "Order entry, stock and accounting all stop together"],
        ["Cost of leaving later", "Low; the data stays in the tools you keep", "Low; same", "High; data and processes move into it"],
        ["Verdict", "<strong>Pilot first</strong> on one channel", "Keep as a fallback for a few simple flows", "Look again if the connected tools are outgrown"],
    ], "Table 4. The software shortlist, tested against how the business will live with it", "cc-opts")
    compare = table(["Measure (from the two maps)", "Before", "After (illustrative)"], [
        ["Times staff key an order's details", "2 (production sheet, then accounting)", "0: the customer enters it once"],
        ["Admin steps done by sales, service and accounting", str(n_admin_before), str(n_admin_after)],
        ["Steps done by the integration platform", "0", str(n_auto_after)],
        ["Paper hand-offs", "1 (the job ticket)", "0"],
        ["Emails written by hand per order (artwork sign-off, invoice, payment follow-up)", "3 or more", "1 (the proof)"],
        ["Where the order lives", "Email, spreadsheet, accounting file, paper ticket", "One order record shared by the connected systems"],
        ["Inventory", "Tracked by hand", "Updated automatically as jobs complete"],
    ], "Table 5. Before and after, counted from Figures 2 and 3 (Figure 3 is illustrative)", "cc-ba")
    budget = table(["Phase", "One-time (estimate)", "Recurring a year"], [
        ["Phase 1 · Pilot (months 1–3)", "Order capture and invoicing for the dealer channel, set-up and training $12,000–25,000", "$1,500–4,000"],
        ["Phase 2 · Extend (months 4–8)", "Other channels, inventory tracking, new accounting system $25,000–50,000", "$4,000–10,000"],
        ["Phase 3 · Improve (months 9–12)", "Reporting and refinements $8,000–15,000", "$2,000–4,000 support"],
        ["Alongside", "Security basics (multi-factor sign-in, backups) $3,000–8,000", "—"],
    ], "Table 6. Budget by phase (Canadian dollars, typical ranges for a business of this size)")
    measures = table(["Measure", "Why it matters", "Start"], [
        ["Order entry time per order", "The cost the project removes", "Now, by sampling a week"],
        ["Days from artwork approval to release", "The wait customers feel", "Now"],
        ["Order-to-cash days", "The cash the project frees", "Now, from invoices"],
        ["On-time delivery rate", "The promise the business sells", "Now"],
        ["Orders entered by customers", "Proof the new route is used", "Phase 1"],
    ], "Table 7. Measures: start four now, before any software arrives")

    body = f"""{CSS}<p class="oee-note"><em>This is a composite case from Chmltech's Consulting case series. It combines patterns I see again and again in small made-to-order manufacturers into one company. The company, its figures and its details are invented or changed, so it describes no single client and publishes no client's data. The process patterns, the pain points and the method are real. The "after" map illustrates a target process; nothing here is a measured result.</em></p>
{glance}
<h2>The situation</h2>
<p>The company makes custom apparel to order: team jerseys, uniforms and corporate wear, each printed and sewn for one customer. It sells through three channels. Dealers and teams buy direct (about 60% of sales). Private-label partners resell its products under their own brands (about 30%). Consumers enquire by phone or email (about 10%). Sales are about $1.5 million, and the owners want $6 million in three years at a 45% gross margin, with 95% of orders delivered on time.</p>
<p>The business competes on getting custom orders right and on time, and its biggest cost is people's time. That is why the growth goal is hard. Every order passes through several pairs of hands, and several screens, before anything is cut. More orders would mean more people doing paperwork, not more garments.</p>
<h2>The approach</h2>
<p>A review like this takes about three weeks and follows the five-step method I use for process and technology work. It starts with the process, not the software: the map decides what to buy, not the other way round.</p>
{method}
<h2>Step 1: map the process as it really runs</h2>
<p>The order-to-cash process is mapped with the people who run it, one step at a time, asking the same questions at each step: who does it, with what tool, what goes wrong, and what could change. It is drawn separately for each channel. Here the front ends differ: dealers email an order with a purchase order attached, private-label partners send an order file with their artwork, and consumers phone or email and are handed to a salesperson. But all three routes converge on the same manual step.</p>
{fig(fig_channels(), 1, "Three ways in, one manual bottleneck. Whatever the channel, customer service keys the order into the production sheet and then again into accounting.")}
<p>From there the path is the same for every order: artwork sign-off, a deposit, a printed job ticket handed to production, the production stages, the final payment, and shipping. Laid out as a swim lane, with one column for each part of the business, the hand-offs become visible.</p>
{fig(fig_before(), 2, "Before: the order-to-cash process as mapped with the team. The red markers are the pain points found on the map; Table 2 lists them.")}
<p>The swim lane shows two things a written description hides. First, before production starts the order goes back and forth between the customer and customer service three times and is keyed twice, and each move is an email, a phone call or a re-keyed record. Second, {n_pain} of the {len(STEPS_BEFORE)} steps carry a pain point. Only one of them touches the factory, and that is record-keeping, not the printing and sewing itself. The losses are in the paperwork around the product.</p>
{pains}
<p>One more finding comes out of a map like this. Production effort varies a great deal by garment, so counting orders says little about how full the factory is. A standard unit of work, the effort of one simple garment, links what sales books to what the factory can make. It costs nothing to adopt and makes every later measure more useful.</p>
<h2>Step 2: diagnose the stages</h2>
<p>The diagnosis grades each stage of order-to-cash on three things a customer and a bank manager both notice: how fast it is, how often it is right, and whether anyone can see where an order stands. Three stages stand out.</p>
{stages}
<p>Production, the part of the business everyone worries about, is the healthiest stage; its one gap, the hand tally, is closed later with the reporting. The work to do is upstream and downstream of it. That changes the shopping list: not a production system, but a way to capture orders once and carry them through to cash.</p>
<p>The tools already in place shape the answer too. The shared production spreadsheet stays: the team trusts it and it is the factory's live schedule. The desktop accounting system goes, because it cannot report without manual work. The online store stays and can take consumer orders. Keeping what works keeps the change small.</p>
<h2>Step 3: choose the technology</h2>
<p>For the stages to fix first, the shortlist is two integration platforms and one all-in-one ERP. Instead of a feature checklist, each was tested against how the business would live with it: what it costs at this volume, how long it takes to set up, what happens on the day it fails, and how hard it is to leave.</p>
{opts}
<p class="oee-note"><em>List prices in US dollars as shown to North American visitors, checked in December 2026 on the vendors' pricing pages and published price trackers. They change often, depend on usage (credits, tasks or users) and may differ in Canadian dollars; check the vendor's page before budgeting.</em></p>
<p>The deciding questions are the last two. An integration platform fails safe: if a flow stops, orders queue and the team falls back to the old route for a day. An ERP replaces the tools the team trusts and makes order entry, stock and accounting depend on one system from the first day. Make suits multi-step flows like this one at the lowest cost per run, so it goes first, in a three-month pilot on the dealer channel. If the pilot does not deliver, the business has lost little and kept its tools. The ERP stays on the list for the day the connected tools are outgrown.</p>
<h2>Step 4: design the future process</h2>
<p>The target process makes five changes: orders entered once by the customer; automated messages at the key steps; stock updated as jobs complete; one flow of data across sales, production, inventory and accounting; and automated invoicing and payment posting. Drawn on the same lanes as the current map, it looks like this. It is an illustration of the target, not a process now running.</p>
{fig(fig_after(), 3, "After (illustrative): the target order-to-cash process once Phases 1 and 2 are in place. Green steps run on the integration platform; staff keep the proof, production, the accounting review and shipping.")}
<p>The customer enters the order once, in the online store or a partner order form. The integration platform creates the job in the production schedule and the customer record, sends the confirmation, and raises the deposit invoice with a pay link. Service sends the artwork proof from the job record. When the customer approves and pays, the platform posts the deposit and releases the job to the schedule. As jobs finish, it updates stock and issues the final invoice, then posts the payment to accounting. Orders ship once paid in full, as before; the difference is that nobody has to check by hand whether they have been.</p>
{compare}
<h2>Step 5: a roadmap the team can fund</h2>
<p>The work starts small. A three-month pilot connects order capture and invoicing for the largest channel only, so the team sees a result quickly and the risk stays low. If it works, the second phase extends it to the other channels, adds inventory tracking and replaces the accounting system. The third phase builds the reporting.</p>
{fig(fig_roadmap(), 4, "The 12-month roadmap: a pilot on one channel, then the rest, then the reporting.")}
{budget}
<p>Four of the measures need no software at all. Sampling order entry time for one week, and pulling approval-to-release days and order-to-cash days from records the business already keeps, gives the baseline that proves whether the project worked.</p>
{measures}
<h2>Security basics</h2>
<p>Connecting systems widens what an attacker can reach, so security belongs in the plan from the start. The Canadian Centre for Cyber Security publishes baseline controls for small businesses, and a short list covers most of the risk for a company like this: multi-factor sign-in on email, accounting and the integration platform; a yearly awareness session for everyone; up-to-date software; access reviewed when people change roles; and backups following the 3-2-1 rule (three copies, on two kinds of storage, one off-site), which matters here because artwork files are large and hard to recreate.</p>
<h2>Lessons for other SMEs</h2>
<p><strong>Map before you buy.</strong> "We need to automate" becomes a list of numbered pain points once the process is on the wall. The swim lane makes it obvious that the losses are in the hand-offs between departments, not in any one department.</p>
<p><strong>Map every channel, then look for where they converge.</strong> Different front ends often hide one shared bottleneck. Fixing that one step helps every channel at once.</p>
<p><strong>Ask what happens when it breaks.</strong> A tool that fails safe and is cheap to leave is a better first step than one that is more capable but takes everything down with it.</p>
<p><strong>Keep the tools people trust.</strong> Connecting the spreadsheet the factory already uses is a smaller change than replacing it. Replace what is genuinely blocking, here the accounting system.</p>
<p><strong>Measure before you start.</strong> A one-week sample of order entry time is the baseline that tells you, a year later, whether the money was well spent.</p>
<p>For the method behind the maps, see <a href="../post/quote-to-cash-process-in-manufacturing.html">the quote-to-cash process in manufacturing</a>, <a href="../post/shorten-quote-to-cash-what-to-fix-first.html">what to fix first to shorten quote-to-cash</a> and <a href="../post/essentials-of-effective-process-documentation.html">the essentials of process documentation</a>. If your orders also pass through too many hands, <a href="../book.html">book a free strategy call</a> or try the <a href="../digital-assessment.html">Digital Assessment</a>.</p>
"""
    return {
        "slug": S_APPAREL,
        "cats": ["case-study", "process-improvement", "digital-technology"],
        "desc": "A composite case: an apparel maker keys every order twice. Before and after process maps, software options with 2026 prices, roadmap and budget.",
        "tags": ["consulting case study", "process mapping", "swim lane", "order-to-cash", "quote-to-cash", "automation", "manufacturing"],
        "related": ["quote-to-cash-process-in-manufacturing", "shorten-quote-to-cash-what-to-fix-first", "essentials-of-effective-process-documentation"],
        "title": TITLES[S_APPAREL],
        "body": body,
        "date": DATE,
        "author": "Quak Foo Lee",
        "read": "11 min read",
        "cover_label": "Consulting case · process mapping",
        "series": {"name": SERIES},
    }


S_MERCH = "consulting-case-study-fixing-quote-to-order-at-a-branded-merchandise-distributor"
TITLES[S_MERCH] = "Consulting Case Study: Fixing Quote-to-Order at a Branded Merchandise Distributor"

M_LANES_BEFORE = [["Customer"], ["Sales"], ["Suppliers"], ["Operations"], ["Accounting"]]
M_STEPS_BEFORE = [
    (0, ["Sends an enquiry", "web form or phone"], "cust", ""),
    (1, ["Discovery call", "notes in the CRM"], "man", ""),
    (1, ["Emails suppliers", "for prices"], "pain", 1),
    (2, ["Reply with prices", "in 1 to 3 days"], "man", ""),
    (1, ["Spreadsheet price", "quote typed by hand"], "pain", 2),
    (0, ["Signs the quote", "e-signature"], "cust", ""),
    (1, ["Retypes the order", "into project board"], "pain", 3),
    (3, ["Types purchase", "orders to suppliers"], "pain", 4),
    (2, ["Make and ship", "to the customer"], "man", ""),
    (3, ["Status updates", "by email"], "pain", 5),
    (4, ["Keys the invoice", "into accounting"], "pain", 6),
    (0, ["Pays by card", "or bank transfer"], "cust", ""),
    (4, ["Matches payments", "from 2 sources"], "pain", 7),
]
M_WAITS_BEFORE = {4, 10}

M_LANES_AFTER = [["Customer"], ["Sales"], ["Business", "suite"], ["Suppliers"], ["Operations"], ["Accounting"]]
M_STEPS_AFTER = [
    (0, ["Asks for a quote", "online form"], "cust", ""),
    (2, ["Creates the lead", "and opportunity"], "auto", ""),
    (1, ["Discovery call", "price book items"], "man", ""),
    (2, ["Price requests", "to suppliers"], "auto", ""),
    (3, ["Reply in the", "supplier form"], "man", ""),
    (2, ["Builds the quote", "with margin rules"], "auto", ""),
    (0, ["Accepts quote", "e-signs online"], "cust", ""),
    (2, ["Order, project,", "deposit invoice"], "auto", ""),
    (4, ["Confirms POs", "created from order"], "man", ""),
    (3, ["Make and ship", "to the customer"], "man", ""),
    (2, ["Portal status,", "final invoice"], "auto", ""),
    (0, ["Pays balance", "by one link"], "cust", ""),
    (2, ["Posts payment", "to accounting"], "auto", ""),
    (5, ["Reviews postings", "exceptions only"], "man", ""),
]
M_WAITS_AFTER = {5, 10}

M_MONTHS = 10
M_PHASES = [("Phase 1 · Quote", 1, 3, BLUE, "CRM, price book, quotes"),
            ("Phase 2 · Order", 4, 7, GREEND, "Orders, POs, customer portal"),
            ("Phase 3 · Cash", 8, 10, ORANGE, "Payments, retire old tools")]


def fig_m_before(standalone=False):
    return swimlane(M_LANES_BEFORE, M_STEPS_BEFORE, M_WAITS_BEFORE,
                    "Swim lane map of the quote-to-order process before the project, with five lanes: customer, sales, suppliers, operations "
                    "and accounting. Thirteen steps. Seven are manual steps with a pain point: sales emails suppliers for prices, builds the "
                    "quote in a spreadsheet and types it by hand, retypes the signed order into a project board, operations types purchase "
                    "orders and sends status updates by email, accounting keys the invoice and matches payments from two sources.",
                    standalone, "Before: quote-to-order as mapped with the team" if standalone else None)


def fig_m_after(standalone=False):
    return swimlane(M_LANES_AFTER, M_STEPS_AFTER, M_WAITS_AFTER,
                    "Illustrative swim lane map of the target quote-to-order process, with six lanes: customer, sales, business suite, "
                    "suppliers, operations and accounting. Fourteen steps. The customer asks for a quote online; the business suite creates "
                    "the lead, sends price requests to suppliers, builds the quote, converts the accepted quote into an order, project and "
                    "deposit invoice, shows status in a customer portal, issues the final invoice and posts the payment. Staff run the "
                    "discovery call, confirm purchase orders and review accounting postings.",
                    standalone, "After (illustrative): one suite from quote to payment" if standalone else None)


TOOLS_BEFORE = ["Website form", "CRM", "Supplier email", "Pricing sheet", "Word processor", "E-signature",
                "Project board", "File sharing", "Team chat", "Accounting", "Card processor", "Bank portal"]
TYPED = {"CRM", "Word processor", "E-signature", "Project board", "Accounting", "Card processor"}   # where the customer's details are typed


def fig_toolmap():
    """Before: one order snakes through twelve tools (3 x 4 grid, every hop face to face, no corners).
    After: one suite and four tools it syncs with (bus with branches into each box's left face)."""
    W, BW, BH, CG, RG, X0, Y0 = 760, 112, 36, 26, 30, 4, 40
    rows = [TOOLS_BEFORE[i:i + 3] for i in range(0, 12, 3)]
    s = txt(X0, 20, "Before: up to 12 tools touch one order", "start", NAVY, 14, True)
    pos = {}
    for r, row in enumerate(rows):
        cols = range(3) if r % 2 == 0 else range(2, -1, -1)              # snake: left to right, then right to left
        for name, c in zip(row, cols):
            x, y = X0 + c * (BW + CG), Y0 + r * (BH + RG)
            pos[name] = (x, y)
            typed = name in TYPED
            s += (f'<rect x="{x}" y="{y}" width="{BW}" height="{BH}" rx="7" fill="{PAINF if typed else MANF}" '
                  f'stroke="{PAINS if typed else MANS}" stroke-width="1.3"/>')
            s += txt(x + BW / 2, y + BH / 2 + 4.3, name, "middle", NAVY, 11.5, True)
    for a, b in zip(TOOLS_BEFORE, TOOLS_BEFORE[1:]):
        (xa, ya), (xb, yb) = pos[a], pos[b]
        st = f'fill="none" stroke="{NAVY}" stroke-width="1.6"'
        if ya == yb and xb > xa:
            s += f'<path d="M{xa + BW},{ya + BH / 2} H{xb - AH}" {st}/>' + head_right(xb, yb + BH / 2)
        elif ya == yb:
            s += f'<path d="M{xa},{ya + BH / 2} H{xb + BW + AH}" {st}/>' + f'<polygon points="{xb + BW + AH},{yb + BH / 2 - 5} {xb + BW + AH},{yb + BH / 2 + 5} {xb + BW},{yb + BH / 2}" fill="{NAVY}"/>'
        else:
            s += f'<path d="M{xa + BW / 2},{ya + BH} V{yb - AH}" {st}/>' + head_down(xb + BW / 2, yb)
    GW = X0 + 3 * BW + 2 * CG
    H = Y0 + 4 * BH + 3 * RG + 40
    s += f'<line x1="{GW + 22}" y1="8" x2="{GW + 22}" y2="{H - 34}" stroke="{LINE}" stroke-dasharray="4 4"/>'
    AX = GW + 44
    s += txt(AX, 20, "After: one suite, 5 tools in all", "start", NAVY, 14, True)
    SX, SY, SW, SH = AX, Y0, 150, 4 * BH + 3 * RG
    s += f'<rect x="{SX}" y="{SY}" width="{SW}" height="{SH}" rx="10" fill="{AUTOF}" stroke="{AUTOS}" stroke-width="1.5"/>'
    s += txt(SX + SW / 2, SY + 26, "Business suite", "middle", NAVY, 13, True)
    for j, t in enumerate(["CRM and quotes", "Price book", "E-signature", "Orders and projects", "Files", "Team chat", "Customer portal", "Invoices"]):
        s += txt(SX + SW / 2, SY + 50 + j * 18, t, "middle", NAVY, 11.5)
    KX, KW = SX + SW + 40, W - (SX + SW + 40) - 4
    kept = ["Email", "Accounting", "Payment link", "Bank portal"]
    ys = [Y0 + i * (BH + RG) + BH / 2 for i in range(4)]
    BUS = SX + SW + 18
    s += f'<path d="M{SX + SW},{SY + SH / 2} H{BUS}" fill="none" stroke="{NAVY}" stroke-width="1.6"/>'
    s += f'<path d="M{BUS},{ys[0]} V{ys[-1]}" fill="none" stroke="{NAVY}" stroke-width="1.6"/>'
    for name, y in zip(kept, ys):
        s += f'<path d="M{BUS},{y} H{KX - AH}" fill="none" stroke="{NAVY}" stroke-width="1.6"/>' + head_right(KX, y)
        s += f'<rect x="{KX}" y="{y - BH / 2}" width="{KW}" height="{BH}" rx="7" fill="{MANF}" stroke="{MANS}" stroke-width="1.3"/>'
        s += txt(KX + KW / 2, y + 4.3, name, "middle", NAVY, 11.5, True)
    ly = H - 12
    s += f'<rect x="{X0}" y="{ly - 11}" width="14" height="14" rx="3" fill="{PAINF}" stroke="{PAINS}" stroke-width="1.3"/>' + txt(X0 + 20, ly, "Customer's details typed here (6 tools)", "start", MUTED, 11.5)
    s += f'<rect x="{X0 + 290}" y="{ly - 11}" width="14" height="14" rx="3" fill="{AUTOF}" stroke="{AUTOS}" stroke-width="1.3"/>' + txt(X0 + 310, ly, "Typed once, shared by every function", "start", MUTED, 11.5)
    return svg("Tool map. Before: one custom order touches up to twelve tools: website form, CRM, supplier email, pricing sheet, "
               "word processor, e-signature, project board, file sharing, team chat, accounting, card processor and bank portal. "
               "The customer's details are typed into six of them. After: one business suite holds CRM and quotes, the price book, "
               "e-signature, orders and projects, files, team chat, the customer portal and invoices, and syncs with four remaining tools: email, "
               "accounting, a payment link and the bank portal. Five tools in all.", W, H, s, 620)


def tabbed(fid, n, caption, panes):
    """One figure with tabs (CSS only, no script): panes = [(key, label, svg)]. The first pane shows by default."""
    radios = "".join(f'<input type="radio" name="{fid}" id="{fid}-{k}"{" checked" if i == 0 else ""}>' for i, (k, _, _) in enumerate(panes))
    labels = "".join(f'<label for="{fid}-{k}">{lab}</label>' for k, lab, _ in panes)
    bodies = "".join(f'<div class="cc-pane cc-pane-{i}"><div style="overflow-x:auto">{svgs}</div></div>' for i, (_, _, svgs) in enumerate(panes))
    return f'<figure class="cc-tabs">{radios}<div class="cc-tablist" role="radiogroup" aria-label="Process map view">{labels}</div>{bodies}\n<figcaption>Figure {n}. {caption}</figcaption>\n</figure>'


CALC2 = """<div class="wc"><section class="calc" aria-label="Calculator: what does retyping cost you?"><p class="calc-t">Calculator: what does retyping cost you?</p>
<p class="calc-i">Enter your own numbers (dollar amounts in Canadian dollars). The calculator shows the time and errors that come from typing the same order details into several tools, and what changes if they are typed once.</p>
<div class="calc-grid"><div class="calc-in">
<div class="sl"><label for="c2o">Orders a month</label><input type="range" id="c2o" min="20" max="1000" step="10" value="150" data-u=""><output id="c2o_o"></output></div>
<div class="sl"><label for="c2t">Times each order's details are typed</label><input type="range" id="c2t" min="1" max="12" step="1" value="8" data-u=" times"><output id="c2t_o"></output></div>
<div class="sl"><label for="c2m">Minutes each time</label><input type="range" id="c2m" min="1" max="10" step="0.5" value="4" data-u=" min"><output id="c2m_o"></output></div>
<div class="sl"><label for="c2r">Staff cost per hour, with benefits</label><input type="range" id="c2r" min="20" max="90" step="1" value="40" data-p="$" data-u=" an hour"><output id="c2r_o"></output></div>
<div class="sl"><label for="c2e">Entries with a mistake</label><input type="range" id="c2e" min="0.1" max="2" step="0.1" value="0.5" data-u="%"><output id="c2e_o"></output></div>
<div class="sl"><label for="c2c">Cost to fix one mistake (reprint, reship, credit)</label><input type="range" id="c2c" min="20" max="600" step="10" value="150" data-p="$"><output id="c2c_o"></output></div>
</div><div class="calc-out" aria-live="polite">
<div class="kpi"><span class="kl">Hours a month spent retyping</span><span class="kv" id="c2_h">–</span></div>
<div class="kpi"><span class="kl">Cost of that time a year</span><span class="kv" id="c2_tc">–</span></div>
<div class="kpi"><span class="kl">Mistakes a year, and their cost</span><span class="kv" id="c2_er">–</span></div>
<div class="kpi good"><span class="kl">Saved a year if details are typed once</span><span class="kv" id="c2_sv">–</span><span class="ks">time and mistakes, before software costs</span></div>
</div></div></section></div>
<script src="../assets/js/cc2.js" defer></script>"""

CC2_JS = """/* Consulting case series, case 2: retyping cost calculator (source: content/articles/client_cases.py, written by it). */
(function(){
const ids=['c2o','c2t','c2m','c2r','c2e','c2c'];
const g=id=>+document.getElementById(id).value;
const money=v=>'$'+Math.round(v).toLocaleString('en-CA');
function out(el){const o=document.getElementById(el.id+'_o');let u=el.dataset.u||'';if(u===' times'&&+el.value===1)u=' time';o.textContent=(el.dataset.p||'')+(+el.value).toLocaleString('en-CA')+u;}
function update(){
 const o=g('c2o'),t=g('c2t'),m=g('c2m'),r=g('c2r'),e=g('c2e')/100,c=g('c2c');
 const hrs=o*t*m/60, tc=hrs*12*r, err=o*12*t*e, ec=err*c;
 const hrs1=o*1*m/60, tc1=hrs1*12*r, err1=o*12*1*e, ec1=err1*c;
 document.getElementById('c2_h').textContent=(hrs<10?hrs.toFixed(1):Math.round(hrs).toLocaleString('en-CA'))+' h';
 document.getElementById('c2_tc').textContent=money(tc);
 document.getElementById('c2_er').textContent=Math.round(err).toLocaleString('en-CA')+' · '+money(ec);
 document.getElementById('c2_sv').textContent=money(Math.max(0,(tc+ec)-(tc1+ec1)));
}
document.addEventListener('DOMContentLoaded',function(){
 ids.forEach(function(id){const el=document.getElementById(id);if(!el)return;out(el);el.addEventListener('input',function(){out(el);update();});});
 if(document.getElementById('c2o'))update();
});
})();
"""


def calc2_defaults():
    o, t, m, r, e, c = 150, 8, 4, 40, 0.005, 150
    hrs = o * t * m / 60; tc = hrs * 12 * r; err = o * 12 * t * e; ec = err * c
    hrs1 = o * m / 60; tc1 = hrs1 * 12 * r; err1 = o * 12 * e; ec1 = err1 * c
    return dict(hrs=hrs, tc=tc, err=err, ec=ec, save=(tc + ec) - (tc1 + ec1))


def merch():
    n_admin_before = sum(1 for ln, _, k, _ in M_STEPS_BEFORE if k in ("man", "pain") and ln in (1, 3, 4))
    n_admin_after = sum(1 for ln, _, k, _ in M_STEPS_AFTER if k == "man" and ln in (1, 4, 5))
    n_auto_after = count(M_STEPS_AFTER, {"auto"})
    n_pain = count(M_STEPS_BEFORE, {"pain"})
    d = calc2_defaults()
    glance = (
        '<div class="cc-glance"><div><span>Company</span>Branded merchandise distributor; products made by partner factories (composite case)</div>'
        '<div><span>Size</span>About $3 million in sales and 15 people; goal of $4 million in three years</div>'
        '<div><span>The question</span>Up to twelve tools, one customer typed six times: connect them, or replace them?</div>'
        '<div><span>The answer</span>Consolidate onto one business suite, to be chosen by a two-week trial on real quotes</div></div>')
    pains = table(["#", "Pain point on the map", "What it costs"], [
        ["1", "Sales emails each supplier for prices on every custom item", "One to three days of waiting before a quote can be written"],
        ["2", "Prices go into a spreadsheet; the quote is typed by hand", "Slow quotes, inconsistent margins, version mistakes"],
        ["3", "The signed quote is retyped into a project board", "Double entry; orders start late"],
        ["4", "Purchase orders to suppliers are typed from the board", "Third copy of the same data; wrong sizes or colours ordered"],
        ["5", "Customers get status updates only by email, when they ask", "Calls and emails that interrupt the team"],
        ["6", "The invoice is keyed again into accounting", "Fourth copy; invoices go out late"],
        ["7", "Payments arrive two ways and are matched to invoices by hand", "Hours lost at month end; unclear who still owes"],
    ], "Table 1. Where the time goes: the seven pain points on the before map (numbers match the red markers in Figure 2)")
    trail = table(["Piece of data", "Typed into", "Times", "After"], [
        ["Customer name, address and contact", "CRM, quote document, e-signature, project board, accounting, card processor", "6", "1"],
        ["Products, quantities and decoration details", "Supplier emails, pricing sheet, quote document, project board, purchase orders", "5", "1"],
        ["Price and margin", "Pricing sheet, quote document, accounting", "3", "1"],
        ["Order status", "Project board, emails to customers, emails to suppliers", "3 places", "1 (portal)"],
    ], "Table 2. The data trail of one custom order", "cc-ready")
    opts = table(["", "Make (connect)", "Zoho One (consolidate)", "Odoo (consolidate)"], [
        ["Website", link("https://www.make.com/en/pricing", "make.com"), link("https://www.zoho.com/one/pricing.html", "zoho.com/one"), link("https://www.odoo.com/pricing", "odoo.com")],
        ["List price, checked December 2026",
         "Free: 1,000 credits a month. Core US$12 a month billed yearly (US$16 monthly) for 10,000 credits",
         "All Employee US$37 per employee a month in year one, billed yearly (higher from year two; US$45 monthly), every employee licensed; Flexible User US$90 per user a month billed yearly (US$105 monthly)",
         "One app free. Standard US$24.90 per user a month in year one, billed yearly, then US$31.10; Custom US$49, then US$61. Success Packs from about US$580 for 4 hours"],
        ["Software cost a year for this company (15 staff, 8 office users)", "About US$150, but all twelve current subscriptions stay",
         "About US$6,700 in year one (All Employee, 15 people); check the renewal rate", "About US$4,700 in year one, then US$5,900 (Custom, 8 users: keeping the current accounting connected needs the external API), plus implementation. Standard is about US$2,400, then US$3,000, if accounting moves into Odoo"],
        ["Tools it replaces", "None", "Web form, CRM, quoting, e-signature, project board, file sharing, team chat, invoicing; adds a customer portal", "Most of the same, with a portal; accounting optional"],
        ["Set-up effort", "Weeks; a flow for each pair of tools", "Two to four months, best with a partner", "Three to four months, usually with a partner"],
        ["If it stops working", "One flow fails; the rest carry on", "Most of the front office stops; go live in stages", "Same as Zoho One"],
        ["Cost of leaving later", "Low", "High", "High"],
        ["Verdict", "Not this time: it connects the sprawl instead of reducing it", "<strong>Finalist</strong>", "<strong>Finalist</strong>"],
    ], "Table 4. The shortlist, priced for this company", "cc-opts")
    rules = table(["Signal", "Points to connecting", "Points to consolidating"], [
        ["Number of tools touching an order", "Three to five", "Eight or more"],
        ["How the team feels about them", "They like them and use them well", "They put up with them"],
        ["Is there one customer record?", "Yes, in one tool the others can read", "No; every tool holds its own copy"],
        ["Overlap between tools", "Little; each does one job", "Several do the same job (files, tasks, invoices)"],
        ["Where the pain is", "Hand-offs between a few systems", "The number of systems itself"],
        ["People leaving", "A few logins to remove", "A dozen logins per person, often missed"],
        ["Budget and appetite for change", "Small budget; results needed within weeks", "Ready for a three- to six-month project"],
    ], "Table 3. Connect or consolidate: the decision rules", "cc-rules")
    compare = table(["Measure (from the two maps)", "Before", "After (illustrative)"], [
        ["Times a new customer's details are typed", "6", "1"],
        ["Admin steps done by sales, operations and accounting", str(n_admin_before), str(n_admin_after)],
        ["Steps done by the business suite", "0", str(n_auto_after)],
        ["Tools that touch an order", "12", "5"],
        ["Where the customer checks status", "Email, on request", "Customer portal"],
        ["Payment routes to reconcile", "2", "1"],
    ], "Table 5. What changes on the map: counts from the two maps in Figure 2 (the after map is illustrative)", "cc-ba")
    budget = table(["Phase", "One-time (estimate)", "Recurring a year"], [
        ["Phase 1 · Quote (months 1–3)", "Suite set-up for CRM, price book and quoting; data clean-up; training $14,000–28,000", "Suite licences US$3,000–7,000 in year one, depending on the finalist and plan"],
        ["Phase 2 · Order (months 4–7)", "Quote-to-order flow, supplier purchase orders, customer portal $15,000–30,000", "Included above"],
        ["Phase 3 · Cash (months 8–10)", "Payment link, accounting link, retire old tools $6,000–12,000", "Less the subscriptions retired"],
        ["Alongside", "Single sign-on, multi-factor sign-in, password manager, backups $3,000–6,000", "—"],
    ], "Table 7. What it costs, phase by phase (Canadian dollars unless marked)")
    measures = table(["Number", "What it tells you", "Where to get it today"], [
        ["Supplier price-reply time", "How long quotes wait on factories", "Dates on supplier emails"],
        ["Quote turnaround and win rate", "Whether faster quotes win more work", "CRM and sent quotes"],
        ["Quote revisions per order", "How often prices or details are retyped and corrected", "Quote document versions"],
        ["Purchase orders corrected after issue", "Mistakes that reach the factory", "Supplier emails"],
    ], "Table 6. Four numbers to start tracking this month")
    lanes = tabbed("cc2map", 2, "The quote-to-order process before, as mapped with the team, and after, as an illustration of the target on one business suite. "
                   "Switch between the two maps with the tabs. Red markers are the pain points in Table 1; green steps would run in the suite.",
                   [("before", f"Before · {len(M_STEPS_BEFORE)} steps, {n_pain} pain points", fig_m_before()),
                    ("after", f"After (illustrative) · {n_auto_after} steps automated", fig_m_after())])

    body = f"""{CSS}<link rel="stylesheet" href="../assets/css/wc.css"><p class="oee-note"><em>This is a composite case from Chmltech's Consulting case series. It combines patterns I see again and again in small distributors that sell custom products made by partner factories. The company, its figures and its details are invented or changed, so it describes no single client and publishes no client's data. The process patterns, the pain points and the method are real. The "after" map illustrates a target process; nothing here is a measured result.</em></p>
<h2>The decision</h2>
<p>The owners of a branded merchandise distributor came with a simple request: which tool should we add next? They sell custom-printed apparel, bags, drinkware and promotional items, made by partner factories, and every problem over the years had been solved with another subscription. A review of how one order moves through the business turned the question round. The company did not need another tool. It needed to decide whether to connect the dozen it had, or replace most of them.</p>
{glance}
<p class="cc-hint">Swipe the figure sideways to see the "after" view.</p>
{fig(fig_toolmap(), 1, "One custom order, up to twelve tools. The customer's details are typed into six of them. After consolidation, one suite holds the customer, the quote, the order and the invoice, and four tools remain around it.")}
<h2>The situation</h2>
<p>The business does not manufacture. Its value is in knowing which factory can make what, at what price and by when, and in managing each order until it arrives. Most sales are custom orders; a small share comes from reorders of stock items. Sales are about $3 million with 15 people, and the owners want $4 million in three years without hiring at the same pace.</p>
<p>Up to twelve tools touch a custom order: the website form, email, a CRM, a pricing spreadsheet, a word processor for quotes, an e-signature service, a project board, file sharing, team chat, accounting software, a card processor and the bank portal. Each was a sensible choice when it was bought. Together they mean that no tool knows what the others hold, and people carry the order from one to the next by typing it again.</p>
<h2>What the map shows</h2>
<p>The sales and operations leads walked the team through a recent custom order, from the first email to the last payment, and the map was drawn as they went. A distributor's map has an extra party, the supplier, and the slowest part of the process sits between the salesperson and the factories. Use the tabs to compare the process today with the target.</p>
{lanes}
<p>Two things stand out on the before map. The quote waits on the suppliers: for every custom item, sales emails factories for prices and waits one to three days before a quote can be written. And {n_pain} of the {len(M_STEPS_BEFORE)} steps carry a pain point, every one of them in the office. The factories do their part; the time goes in typing the same order into one tool after another.</p>
{pains}
<h2>What the data trail shows</h2>
<p>For a business with many tools, the most telling diagnosis is not a score but a trail: follow each piece of order data from the moment it is first heard and count how many times someone types it.</p>
{trail}
<p>Repeat customers skip the first row, but every order still carries its products, prices and status through five or more tools. That typing has a cost in hours and in mistakes: a size keyed wrong on a purchase order means a reprint and a late delivery. Products and price alone are typed about eight times per order (Table 2); a new customer adds six more. With 150 orders a month at four minutes a time, and one entry in two hundred going wrong, the retyping costs this company about {money_k(d['tc'])} a year in time and about {money_k(d['ec'])} in mistakes. Try it with your own numbers.</p>
{CALC2}
<h2>Connect or consolidate</h2>
<p>There are two ways to stop the retyping. One is to keep every tool and connect them with an integration platform, as in the <a href="../post/consulting-case-study-mapping-order-to-cash-at-a-made-to-order-apparel-maker.html">apparel maker case</a>, where a handful of well-liked tools mostly needed joining up. The other is to replace most of them with one business suite that holds the customer, the quote, the order and the invoice in a single record. These are the signals I use to decide.</p>
{rules}
<p>This company sits in the right-hand column on every row. Connecting twelve tools would mean dozens of flows to build and maintain, and the data would still live in twelve places. So the shortlist was one integration platform, kept as the benchmark, and two suites.</p>
{opts}
<p class="oee-note"><em>List prices in US dollars as shown to North American visitors, checked in December 2026 on the vendors' pricing pages and published price trackers. Annual costs are rounded and assume yearly billing. Prices change often and may differ in Canadian dollars; check the vendor's page before budgeting.</em></p>
<p>Both suites cover the CRM, quoting, projects, invoicing and a customer portal. Zoho One suits a company that wants everything from one vendor and licenses every employee; Odoo is cheaper per office user on its basic plan, but keeping the current accounting connected needs its Custom plan, and it usually needs an implementation partner. Rather than decide on a feature list, the plan runs a two-week trial of both with the same three real quotes, from enquiry to signed order, and picks the one the sales team finishes faster and with fewer questions. Accounting stays where it is in the first year; it is the one tool the team already trusts.</p>
<h2>The target and the plan</h2>
<p>In the target process (the "After" tab in Figure 2), the customer asks for a quote through an online form, which creates the lead. After the discovery call, sales picks items from a price book. For custom items the suite sends price requests to suppliers from a template, and suppliers reply in a simple form instead of an email. The suite builds the quote with the company's margin rules, and the customer accepts and signs it online. Acceptance turns the quote into an order, a project and a deposit invoice in one step, and purchase orders are created from the order for operations to confirm. Customers see status in a portal, the final invoice goes out with one payment link, and the payment is posted to accounting.</p>
{compare}
<p>Four numbers show whether the change is working, and all four can be tracked from today, before any software arrives.</p>
{measures}
<p>The work follows the order of the process. Quotes come first, because they are where customers wait and where sales are won. Orders, purchase orders and the portal follow once the quote is in the suite. Cash comes last: a single payment link, the accounting connection, and the retirement of the tools the suite has replaced, each with an end date so the savings actually happen. Fewer tools is also a security gain: one sign-on with multi-factor sign-in replaces a dozen logins, and a leaver is removed from one place instead of twelve.</p>
{fig(fig_roadmap(M_PHASES, M_MONTHS, "Roadmap over 10 months: Phase 1 quote, with CRM, price book and quotes, in months 1 to 3; Phase 2 order, with orders, purchase orders and the customer portal, in months 4 to 7; Phase 3 cash, with payments and retiring old tools, in months 8 to 10."), 3, "The 10-month roadmap: quote, then order, then cash.")}
{budget}
<p>If your business also has more tools than it can keep track of, <a href="../book.html">book a free strategy call</a> or try the <a href="../digital-assessment.html">Digital Assessment</a>. For the process method behind the maps, see <a href="../post/essentials-of-effective-process-documentation.html">the essentials of process documentation</a>.</p>
"""
    return {
        "slug": S_MERCH,
        "cats": ["case-study", "process-improvement", "digital-technology"],
        "desc": "A composite case: a distributor types each customer six times across up to twelve tools. Connect or consolidate? Tool map, process maps, calculator, prices.",
        "tags": ["consulting case study", "process mapping", "swim lane", "quote-to-order", "tool consolidation", "CRM", "distribution"],
        "related": ["consulting-case-study-mapping-order-to-cash-at-a-made-to-order-apparel-maker", "quote-to-cash-process-in-manufacturing", "essentials-of-effective-process-documentation"],
        "title": TITLES[S_MERCH],
        "body": body,
        "date": "2026-12-05",
        "author": "Quak Foo Lee",
        "read": "10 min read",
        "cover_label": "Consulting case · quote-to-order",
        "series": {"name": SERIES},
    }


def money_k(v):
    return f"${round(v, -3):,.0f}" if v >= 1000 else f"${round(v):,}"


def more_cases(slug):
    """'More consulting cases' list at the end of every case: all the other cases in the series."""
    others = [s for s in TITLES if s != slug]
    if not others: return ""
    return ("<h2>More consulting cases</h2>\n<ul>" + "".join(f'<li><a href="../post/{s}.html">{TITLES[s]}</a></li>' for s in others) + "</ul>\n")


ARTICLES = [apparel, merch]

if __name__ == "__main__":
    if "--svg" in sys.argv:
        out = sys.argv[sys.argv.index("--svg") + 1] if len(sys.argv) > sys.argv.index("--svg") + 1 else "."
        os.makedirs(out, exist_ok=True)
        for name, f in (("swimlane_before", fig_before), ("swimlane_after", fig_after),
                        ("merch_swimlane_before", fig_m_before), ("merch_swimlane_after", fig_m_after)):
            open(os.path.join(out, name + ".svg"), "w", encoding="utf-8").write(f(standalone=True).replace("width:100%;height:auto;display:block;min-width:640px", ""))
        sys.exit()
    open(os.path.join(HERE, "..", "..", "assets", "js", "cc2.js"), "w", encoding="utf-8").write(CC2_JS)
    for make in ARTICLES:
        a = make()
        a["body"] += more_cases(a["slug"])
        p = os.path.join(HERE, a["slug"] + ".json")
        json.dump(a, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("wrote", p, len(a["body"]))
