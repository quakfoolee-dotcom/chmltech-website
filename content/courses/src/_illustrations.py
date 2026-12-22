"""Static SVG illustrations for the Choosing ERP course (V5.160). Drawn with the Business Central
series helpers so they match the swim lanes. Each function returns an <svg> sized for the 760 px lesson
column; fig() wraps it with a caption."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "articles", "bc"))
from bcommon import C, svg_open, defs, rect, line, txt, box, path, circle  # noqa: E402

TEAL_SCALE = {1: "#f3f8f8", 2: "#d6ebe9", 3: "#a9d4d0", 4: "#5fb0a8", 5: "#0e7f78"}


def _open(w, h, label, min_w=560):
    return svg_open(w, h, label).replace("<svg ", f'<svg style="width:100%;height:auto;min-width:{min_w}px" ', 1)


def fig(svg, caption):
    return (f'<figure style="margin:20px 0"><div class="fig-scroll" tabindex="0" role="region" aria-label="Figure; scroll sideways to see all of it">{svg}</div>'
            f'<p class="fig-hint">Scroll sideways to see the whole figure.</p>'
            f'<figcaption style="font-size:14px;color:#5b6676;margin-top:6px">{caption}</figcaption></figure>')


def islands():
    """Lesson 1: data typed between islands today, versus one system of record."""
    W, H, u = 760, 330, "isl"
    s = _open(W, H, "Today: orders re-keyed between spreadsheets, email and an accounting package. After: one system shared by every team.") + defs(u) + defs(u + "r", C["red"])
    s += rect(0, 0, 486, H, "#fbf3f1", 8) + rect(500, 0, 260, H, "#eef6f5", 8)
    s += txt(16, 26, "Today: islands of data", 15, C["red"], "start", "700") + txt(516, 26, "After: one system of record", 15, C["teal"], "start", "700")
    nodes = {"web": (18, 50, "Web store"), "mail": (18, 150, "Email and|phone orders"), "sheet": (178, 100, "Order|spreadsheet"),
             "acct": (338, 50, "Accounting|package"), "stock": (178, 230, "Stock|spreadsheet"), "pick": (338, 170, "Printed|pick lists"),
             "bank": (338, 262, "Bank|statements")}
    bw, bh = 128, 52
    for k, (x, y, t) in nodes.items():
        s += box(x, y, bw, bh, t, "#ffffff", C["navy"], 13)

    def red(p, lab, lx, ly):
        return path(p, u + "r", C["red"], 1.6, "5 4") + txt(lx, ly, lab, 11.5, C["red"], "middle", "600")
    s += red([(146, 76), (162, 76), (162, 120), (178, 120)], "", 0, 0) + txt(152, 68, "re-keyed", 11.5, C["red"], "start", "600")
    s += red([(146, 176), (162, 176), (162, 136), (178, 136)], "", 0, 0) + txt(152, 196, "re-keyed", 11.5, C["red"], "start", "600")
    s += red([(306, 116), (322, 116), (322, 76), (338, 76)], "", 0, 0) + txt(322, 44, "re-keyed", 11.5, C["red"], "middle", "600")
    s += red([(306, 136), (322, 136), (322, 196), (338, 196)], "", 0, 0) + txt(327, 160, "printed", 11.5, C["red"], "start", "600")
    s += red([(242, 152), (242, 230)], "", 0, 0) + txt(248, 196, "phone call", 11.5, C["red"], "start", "600")
    s += red([(466, 288), (477, 288), (477, 76), (466, 76)], "", 0, 0) + txt(402, 326, "matched to the books by hand", 11.5, C["red"], "middle", "600")
    # hub and spokes
    cx, cy = 630, 178
    s += circle(cx, cy, 46, "#ffffff", C["teal"], 2) + txt(cx, cy - 4, "One", 13, C["teal"], "middle", "700") + txt(cx, cy + 13, "database", 13, C["teal"], "middle", "700")
    import math
    spokes = ["Sales", "Purchasing", "Warehouse", "Finance", "Web store", "Bank feed"]
    for i, lab in enumerate(spokes):
        a = -math.pi / 2 + i * 2 * math.pi / len(spokes)
        x1, y1 = cx + 48 * math.cos(a), cy + 48 * math.sin(a)
        x2, y2 = cx + 96 * math.cos(a), cy + 96 * math.sin(a)
        s += line(x1, y1, x2, y2, C["teal"], 1.6)
        s += box(x2 - 42, y2 - 14, 84, 28, lab, "#eef6f5", C["teal"], 12)
    s += txt(630, 318, "Entered once, seen by everyone", 12.5, C["mute"], "middle")
    return s + "</svg>"


def payback_curve():
    """Lesson 4: cumulative net cash, base case and 30% lower."""
    W, H, u = 760, 340, "pay"
    L, R, T, B = 86, 730, 30, 286
    lo, hi = -300000, 250000
    X = lambda yr: L + (R - L) * yr / 5
    Y = lambda v: T + (B - T) * (hi - v) / (hi - lo)
    base = [0, -267914, -149570, -31226, 87118, 205462]
    low = [0, -280540, -212699, -144858, -77017, -9177]
    s = _open(W, H, "Cumulative net cash over five years: base case pays back after about 39 months; with benefits 30% lower it does not pay back within five years.") + defs(u)
    for v in range(-300000, 250001, 100000):
        s += line(L, Y(v), R, Y(v), "#e8edf3", 1) + txt(L - 8, Y(v) + 4, ("−$" if v < 0 else "$") + f"{abs(v) // 1000}k", 11.5, C["mute"], "end")
    s += line(L, Y(0), R, Y(0), C["ink"], 1.4)
    for yr in range(6):
        s += txt(X(yr), B + 20, "Start" if yr == 0 else f"Year {yr}", 12, C["mute"], "middle")
    for data, col, dash in ((low, C["amber"], "6 4"), (base, C["teal"], "")):
        d = "M" + " L".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(data))
        da = f' stroke-dasharray="{dash}"' if dash else ""
        s += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3"{da}/>'
        for i, v in enumerate(data):
            s += circle(X(i), Y(v), 3.5, col)
    px = X(3.264)
    s += line(px, Y(0) - 70, px, Y(0), C["navy"], 1.2, "3 3") + circle(px, Y(0), 5, C["navy"])
    s += txt(px - 8, Y(0) - 76, "Payback after about 39 months", 12.5, C["navy"], "end", "700")
    s += txt(X(5) - 6, Y(205462) - 10, "$205k", 12.5, C["teal"], "end", "700")
    s += txt(X(5) - 6, Y(-9177) + 22, "−$9k", 12.5, "#a8701f", "end", "700")
    s += rect(L + 10, T + 2, 16, 4, C["teal"], 1) + txt(L + 32, T + 8, "Base case", 12.5, C["ink"])
    s += f'<line x1="{L + 120}" y1="{T + 4}" x2="{L + 136}" y2="{T + 4}" stroke="{C["amber"]}" stroke-width="3" stroke-dasharray="6 4"/>' + txt(L + 142, T + 8, "Benefits 30% lower", 12.5, C["ink"])
    return s + "</svg>"


def funnel():
    """Lesson 6: long list to shortlist."""
    W, H = 760, 250
    s = _open(W, H, "Long list of eight systems screened on five knock-out criteria to a shortlist of three.")
    bands = [(40, 440, "Long list: 8 systems", "#3d6fb6"), (100, 380, "5 knock-out criteria, pass or fail", "#2f5f9e"), (160, 320, "Shortlist: A, B and C", C["teal"])]
    y = 20
    for i, (indent, w, lab, col) in enumerate(bands):
        x0, x1 = indent, indent + w + (40 - indent) * 2 * 0
        top_l, top_r = 40 + i * 60, 520 - i * 60
        bot_l, bot_r = 40 + (i + 1) * 60, 520 - (i + 1) * 60
        if i == 2:
            bot_l, bot_r = top_l + 10, top_r - 10
        s += f'<path d="M{top_l},{y} L{top_r},{y} L{bot_r},{y + 62} L{bot_l},{y + 62} Z" fill="{col}"/>'
        s += txt((top_l + top_r) / 2, y + 37, lab, 15, "#ffffff", "middle", "700")
        y += 72
    notes = [("Out: D and H", "no batch recipes"), ("Out: E", "five-year cost near $900,000"), ("Out: F", "no food or distribution references"), ("Out: G", "no Canadian partner")]
    for i, (a, b) in enumerate(notes):
        yy = 34 + i * 54
        s += rect(540, yy - 18, 212, 42, "#fbf3f1", 6, f'stroke="{C["red"]}" stroke-width="1"')
        s += txt(552, yy, a, 13, C["red"], "start", "700") + txt(552, yy + 16, b, 11.5, C["mute"])
    return s + "</svg>"


def answer_scale():
    """Lesson 7: how a requirement is met, from lowest to highest cost and risk."""
    W, H, u = 760, 200, "ans"
    s = _open(W, H, "Answer types from standard to not met, with cost and risk rising from left to right.") + defs(u)
    items = [("Standard", "Works out of the box", "#23734a"), ("Configured", "Settings, no code", "#9fd08a"),
             ("Add-on", "Another product to buy and support", C["amber"]), ("Customized", "Code to build and keep through upgrades", "#e7a15a"),
             ("Not met", "A gap: workaround or another system", "#a63d27")]
    dark = {"Configured", "Add-on", "Customized"}
    w, g = 136, 10
    for i, (a, b, col) in enumerate(items):
        x = 14 + i * (w + g)
        s += rect(x, 30, w, 46, col, 8) + txt(x + w / 2, 59, a, 15, C["ink"] if a in dark else "#ffffff", "middle", "700")
        words, lines, cur = b.split(), [], ""
        for wd in words:
            if len(cur) + len(wd) > 20:
                lines.append(cur); cur = wd
            else:
                cur = (cur + " " + wd).strip()
        lines.append(cur)
        for j, ln in enumerate(lines):
            s += txt(x + w / 2, 98 + j * 16, ln, 12, C["ink"], "middle")
    s += path([(30, 168), (730, 168)], u, C["navy"], 2) + txt(380, 190, "Cost, effort and upgrade risk generally rise", 13, C["navy"], "middle", "700")
    return s + "</svg>"


def recall_times():
    """Lesson 8: mock-recall times in the demonstrations against the 15-minute limit."""
    W, H = 760, 190
    L, R = 214, 700
    X = lambda m: L + (R - L) * m / 16
    s = _open(W, H, "Mock recall in the demonstrations: System B 3 minutes, System A 11 minutes, System C 14 minutes, against a 15-minute limit.")
    rows = [("System B: standard", 3, C["teal"]), ("System A: configured report", 11, "#3d6fb6"), ("System C: add-on and export", 14, C["amber"])]
    for i, (lab, m, col) in enumerate(rows):
        y = 26 + i * 44
        s += txt(L - 10, y + 20, lab, 13, C["ink"], "end") + rect(L, y + 4, X(m) - L, 24, col, 4) + txt(X(m) - 8, y + 21, f"{m} min", 13, C["ink"] if col == C["amber"] else "#ffffff", "end", "700")
    s += line(X(15), 16, X(15), 160, C["red"], 1.6, "5 4") + txt(X(15), 178, "15-minute limit", 12, C["red"], "middle", "700")
    for m in (0, 5, 10):
        s += txt(X(m), 178, f"{m}", 11.5, C["mute"], "middle")
    return s + "</svg>"


def heatmap():
    """Lesson 9: Cedar Ridge's scorecard as a heat map."""
    crit = [("Fit to must-have scenarios", "35%", [4, 5, 3]), ("Usability", "15%", [4, 3, 4]), ("Partner and references", "20%", [4, 3, 3]),
            ("Five-year total cost", "20%", [3, 4, 5]), ("Technology, integration, security, AI", "10%", [4, 3, 3])]
    W, H = 760, 362
    x0, cw, ch, y0 = 330, 120, 42, 46
    s = _open(W, H, "Scorecard heat map: darker cells are higher scores. Weighted totals: A 3.80, B 3.90, C 3.55.")
    for j, n in enumerate("ABC"):
        s += txt(x0 + j * cw + cw / 2, 32, f"System {n}", 14, C["navy"], "middle", "700")
    for i, (c, w, sc) in enumerate(crit):
        y = y0 + i * ch
        s += txt(16, y + 26, c, 13, C["ink"]) + txt(x0 - 14, y + 26, w, 13, C["mute"], "end")
        for j, v in enumerate(sc):
            s += rect(x0 + j * cw + 2, y + 2, cw - 4, ch - 4, TEAL_SCALE[v], 4)
            s += txt(x0 + j * cw + cw / 2, y + 27, str(v), 16, "#ffffff" if v == 5 else C["ink"], "middle", "700")
    y = y0 + len(crit) * ch + 10
    s += txt(16, y + 26, "Weighted score", 14, C["navy"], "start", "700")
    for j, (v, win) in enumerate(((3.80, False), (3.90, True), (3.55, False))):
        s += rect(x0 + j * cw + 2, y + 2, cw - 4, ch - 4, "#ffffff", 4, f'stroke="{C["navy"] if win else C["light"]}" stroke-width="{2.5 if win else 1}"')
        s += txt(x0 + j * cw + cw / 2, y + 28, f"{v:.2f}", 17, C["navy"], "middle", "700")
    for k in range(1, 6):
        s += rect(332 + (k - 1) * 44, 342, 40, 12, TEAL_SCALE[k], 2, f'stroke="{C["light"]}" stroke-width="1"') + txt(332 + (k - 1) * 44 + 20, 338, str(k), 11, C["mute"], "middle")
    s += txt(322, 352, "Score", 12, C["mute"], "end")
    return s + "</svg>"


def negotiation():
    """Lesson 11: ask, accept and walk-away zones for two terms, with the agreed point. Better terms on the left in both bars."""
    W, H = 760, 236
    L, R = 250, 730
    s = _open(W, H, "Negotiating ranges. Renewal increase cap: ask 3% or less, can accept up to 5%, walk away above 5% or with no cap; agreed 4%. Read-only access after exit: ask 90 days or more, can accept 60, walk away below 60; agreed 90 days.")
    def bar(y, title, sub, zones, lo, hi, agreed, alab, ticks):
        X = lambda v: L + (R - L) * (v - lo) / (hi - lo)
        out = txt(16, y + 14, title, 14, C["navy"], "start", "700") + txt(16, y + 32, sub, 12, C["mute"])
        for a, b, col, lab, tc in zones:
            x1, x2 = sorted((X(a), X(b)))
            out += rect(x1, y, x2 - x1, 30, col, 0) + txt((x1 + x2) / 2, y + 20, lab, 12.5, tc, "middle", "700")
        out += f'<path d="M{X(agreed):.1f},{y - 4} l-7,-12 l14,0 z" fill="{C["navy"]}"/>' + txt(X(agreed), y - 20, alab, 12.5, C["navy"], "middle", "700")
        for t, lab in ticks:
            out += txt(X(t), y + 48, lab, 11.5, C["mute"], "middle")
        return out
    s += bar(50, "Renewal price increase", "cap per year", [(0, 3, "#23734a", "Ask: 3% or less", "#ffffff"), (3, 5, C["amber"], "Can accept", C["ink"]), (5, 8, "#a63d27", "Walk away", "#ffffff")], 0, 8, 4, "Agreed 4%",
             [(0, "0%"), (3, "3%"), (5, "5%"), (6.5, "above 5% or no cap")])
    s += bar(150, "Read-only access after exit", "days (fewer is worse)", [(90, 120, "#23734a", "Ask: 90 days+", "#ffffff"), (60, 90, C["amber"], "Can accept", C["ink"]), (0, 60, "#a63d27", "Walk away: under 60", "#ffffff")], 120, 0, 90, "Agreed 90 days",
             [(90, "90"), (60, "60"), (0, "0")])
    return s + "</svg>"


def cleansing():
    """Lesson 14: records before cleansing and records migrated."""
    rows = [("Customers", 2400, 1150), ("Items", 3800, 2100), ("Suppliers", 610, 240), ("Price lists", 26, 15)]
    W, H = 760, 230
    L, R = 120, 560
    s = _open(W, H, "Records before cleansing and records migrated: customers 2,400 to 1,150; items 3,800 to 2,100; suppliers 610 to 240; price lists 26 to 15.")
    for i, (lab, b, a) in enumerate(rows):
        y = 20 + i * 48
        s += txt(L - 10, y + 22, lab, 13.5, C["ink"], "end", "600")
        s += rect(L, y + 6, R - L, 26, "#e8edf3", 4) + rect(L, y + 6, (R - L) * a / b, 26, C["teal"], 4)
        s += txt(L + 8, y + 24, f"{a:,} migrated", 12.5, "#ffffff", "start", "700")
        s += txt(R + 10, y + 24, f"of {b:,}: {100 - round(100 * a / b)}% fewer", 12.5, C["mute"])
    s += rect(L, 214, 14, 10, C["teal"], 2) + txt(L + 20, 223, "Migrated", 12, C["mute"]) + rect(L + 100, 214, 14, 10, "#e8edf3", 2) + txt(L + 120, 223, "Removed: inactive, obsolete, duplicate or consolidated", 12, C["mute"])
    return s + "</svg>"


def cutover():
    """Lesson 15: the cut-over weekend as a Gantt chart, Friday 12:00 to Monday 12:00."""
    W, H = 760, 300
    L, R, T = 250, 740, 44
    X = lambda h: L + (R - L) * h / 72          # hours from Friday 12:00
    rows = [("Order cut-off", 2, None, "m"), ("Old system read-only", 4, None, "m"), ("Count stock by lot (two shifts)", 6, 24, "b"),
            ("Final data load and reconcile", 24, 32, "b"), ("Key-user tests; finance sign-off", 45, 49, "b"), ("Go confirmation with sponsor", 51, None, "m"),
            ("Warehouse live on scanners", 66, None, "m")]
    s = _open(W, H, "Cut-over weekend from Friday afternoon to Monday morning: cut-off, read-only, stock count, data load, tests and sign-off, go confirmation, go-live.")
    for d, (lab, h0) in enumerate((("Friday", 0), ("Saturday", 12), ("Sunday", 36), ("Monday", 60))):
        h1 = (12, 36, 60, 72)[d]
        s += rect(X(h0), T - 30, X(h1) - X(h0), H - T + 20, "#f4f6fa" if d % 2 else "#fbfcfe", 0)
        s += txt((X(h0) + X(h1)) / 2, T - 12, lab, 13, C["navy"], "middle", "700")
    for h in range(0, 73, 12):
        s += line(X(h), T - 2, X(h), H - 22, "#dde3ea", 1, "2 3")
    for i, (lab, a, b, k) in enumerate(rows):
        y = T + 8 + i * 34
        s += txt(L - 10, y + 16, lab, 12.5, C["ink"], "end")
        if k == "b":
            s += rect(X(a), y + 3, X(b) - X(a), 20, C["teal"], 4)
        else:
            cx = X(a)
            s += f'<path d="M{cx:.1f},{y + 2} l10,11 l-10,11 l-10,-11 z" fill="{C["amber"] if lab.startswith("Go") or lab.startswith("Warehouse") else C["navy"]}"/>'
            s += txt(cx + (-14 if a > 60 else 14), y + 17, {2: "Fri 14:00", 4: "Fri 16:00", 51: "Sun 15:00", 66: "Mon 06:00"}[a], 11.5, C["ink"], "end" if a > 60 else "start")
    for h, lab in ((0, "12:00"), (12, "00:00"), (24, "12:00"), (36, "00:00"), (48, "12:00"), (60, "00:00"), (72, "12:00")):
        s += txt(X(h), H - 6, lab, 11, C["mute"], "middle")
    return s + "</svg>"
