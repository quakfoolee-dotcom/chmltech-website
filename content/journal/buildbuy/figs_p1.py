"""Figures for Paper 1 (Vol. 106, Issue 30): routes map, decision tree, 3-year cash curves.
Same palette and connector rules as Issue 29 (right-angle arrows; line stops at the head's base)."""
import sys
from pathlib import Path
sys.path.insert(0, "/home/claude/work")
from figs import SVG, INK, BLUE, GREY, LIGHT, EDGE, PALE, AMBER, AMBER_FILL, FONT

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/home/claude/work/p1/figs")
OUT.mkdir(parents=True, exist_ok=True)


def strip_title(svg_text):
    # the journal renderer adds role/title itself
    import re
    svg_text = re.sub(r'<title id="[^"]*">.*?</title>', "", svg_text, count=1)
    return svg_text.replace(' role="img" aria-labelledby="fig-1-t"', "").replace(' role="img" aria-labelledby="fig-2-t"', "").replace(' role="img" aria-labelledby="fig-3-t"', "")


# ---------------------------------------------------------------- Figure 1: the three routes
def fig_routes():
    W, H = 1000, 470
    s = SVG(W, H, "", "fig-1")
    x0, y0, x1, y1 = 110, 40, 940, 400          # plot area
    s.rect(x0, y0, x1 - x0, y1 - y0, "#f7f9fc", EDGE, 0.8, 0)
    # axes arrows
    s.path([(x0, y1), (x1 + 20, y1)], INK)
    s.path([(x0, y1), (x0, y0 - 20)], INK)
    s.text((x0 + x1) / 2, y1 + 34, "Skills and effort the firm must supply", 12.5, INK, 600)
    s.add(f'<text x="38" y="{(y0 + y1) / 2}" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{INK}" '
          f'text-anchor="middle" transform="rotate(-90 38 {(y0 + y1) / 2})">Control over what the agent may do</text>')
    s.text(x0 + 6, y1 + 16, "low", 10.5, GREY, 500, "start")
    s.text(x1 - 6, y1 + 16, "high", 10.5, GREY, 500, "end")
    s.text(x0 - 10, y1 - 10, "low", 10.5, GREY, 500, "end")
    s.text(x0 - 10, y0 + 10, "high", 10.5, GREY, 500, "end")
    b = s.box(160, 280, 200, 84, ["Buy", "agent inside software", "you already use"], "system", 12)
    c = s.box(430, 170, 200, 84, ["Configure", "no-code or low-code", "agent builder"], "agent", 12)
    d = s.box(732, 64, 200, 84, ["Build", "code, an agent SDK", "and your own tools"], "human", 12)
    h = s.box(510, 52, 200, 70, ["Hybrid", "any route + your own", "rules and pricing server"], "flag", 11.5)
    # dashed arrows from buy and configure up to hybrid
    s.path([(b[0] + b[2] / 2, b[1]), (b[0] + b[2] / 2, h[1] + h[3] / 2), (h[0], h[1] + h[3] / 2)], AMBER, dash=True)
    s.text(b[0] + b[2] / 2 + 10, h[1] + h[3] / 2 - 8, "add the boundary", 10, AMBER, 600, "start")
    s.path([(c[0] + 100, c[1]), (c[0] + 100, h[1] + h[3])], AMBER, dash=True)
    s.text(c[0] + 108, (c[1] + h[1] + h[3]) / 2, "add the boundary", 10, AMBER, 600, "start")
    return s


# ---------------------------------------------------------------- Figure 2: decision tree
def fig_tree():
    W, H = 1000, 560
    s = SVG(W, H, "", "fig-2")
    q1 = s.diamond(150, 110, 230, 120, ["Does software you", "already use offer an agent", "for this process?"], 10.5)
    q2 = s.diamond(470, 110, 230, 120, ["Can it apply your rules,", "hold drafts for release", "and log every step?"], 10.5)
    buy = s.box(700, 80, 270, 60, ["Buy: pilot it in draft mode", "against your answer key"], "system", 11.5)
    q3 = s.diamond(470, 300, 230, 120, ["Do you have, or can you", "hire, someone to maintain", "it after launch?"], 10.5)
    wait = s.box(700, 270, 270, 60, ["Wait: fix data and procedure", "first, then ask again"], "end", 11)
    q4 = s.diamond(470, 480, 230, 120, ["Is the process core to", "how you win work, or are", "control needs unusual?"], 10.5)
    bld = s.box(700, 450, 270, 60, ["Build, with the partner", "who will maintain it"], "human", 11.5)
    cfg = s.box(16, 450, 268, 60, ["Configure, with your own", "rules and pricing server"], "agent", 11.5)
    s.path([(q1[0] + q1[2], 110), (q2[0], 110)]); s.text(q1[0] + q1[2] + 10, 98, "yes", 10, GREY, 600, "start")
    s.path([(q2[0] + q2[2], 110), (buy[0], 110)]); s.text(q2[0] + q2[2] + 8, 98, "yes", 10, GREY, 600, "start")
    s.path([(470, q2[1] + q2[3]), (470, q3[1])]); s.text(478, q2[1] + q2[3] + 20, "no", 10, GREY, 600, "start")
    s.path([(150, q1[1] + q1[3]), (150, 300), (q3[0], 300)]); s.text(158, q1[1] + q1[3] + 20, "no", 10, GREY, 600, "start")
    s.path([(q3[0] + q3[2], 300), (wait[0], 300)]); s.text(q3[0] + q3[2] + 8, 288, "no", 10, GREY, 600, "start")
    s.path([(470, q3[1] + q3[3]), (470, q4[1])]); s.text(478, q3[1] + q3[3] + 20, "yes", 10, GREY, 600, "start")
    s.path([(q4[0] + q4[2], 480), (bld[0], 480)]); s.text(q4[0] + q4[2] + 8, 468, "yes", 10, GREY, 600, "start")
    s.path([(q4[0], 480), (cfg[0] + cfg[2], 480)]); s.text(q4[0] - 8, 468, "no", 10, GREY, 600, "end")
    return s


# ---------------------------------------------------------------- Figure 3: cumulative net cash
def fig_cash(routes):
    W, H = 1000, 460
    s = SVG(W, H, "", "fig-3")
    x0, y0, x1, y1 = 110, 30, 780, 390
    months = 36
    vals = {k: [(-r["setup"] + (r["benefit"] - r["run"]) * m / 12) for m in range(months + 1)] for k, r in routes.items()}
    b = routes["Buy"]
    vals["Buy, if it fitted fully"] = [(-b["setup"] + (routes["Build"]["benefit"] - b["run"]) * m / 12) for m in range(months + 1)]
    lo = min(min(v) for v in vals.values()); hi = max(max(v) for v in vals.values())
    lo = -20000; hi = 60000
    X = lambda m: x0 + (x1 - x0) * m / months
    Y = lambda v: y1 - (y1 - y0) * (v - lo) / (hi - lo)
    for v in range(-20000, 60001, 10000):
        s.add(f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x1}" y2="{Y(v):.1f}" stroke="{"#9ab0c8" if v == 0 else "#e6ecf3"}" stroke-width="{1.2 if v == 0 else 0.8}"/>')
        s.text(x0 - 10, Y(v), f"{v/1000:+.0f}k".replace("+0k", "0"), 10.5, GREY, 500, "end")
    for m in range(0, months + 1, 6):
        s.text(X(m), y1 + 18, str(m), 10.5, GREY, 500)
    s.text((x0 + x1) / 2, y1 + 42, "Months from start", 12, INK, 600)
    s.add(f'<text x="34" y="{(y0 + y1) / 2}" font-family="{FONT}" font-size="12" font-weight="600" fill="{INK}" '
          f'text-anchor="middle" transform="rotate(-90 34 {(y0 + y1) / 2})">Cumulative net benefit (CAD)</text>')
    style = {"Buy": (EDGE, "6 4", 2.4), "Configure": (BLUE, None, 2.8), "Build": (INK, None, 2.4),
             "Buy, if it fitted fully": (AMBER, "2 4", 2.0)}
    labels = []
    for k, v in vals.items():
        col, dash, sw = style[k]
        d = " ".join(f"{'M' if i == 0 else 'L'}{X(i):.1f},{Y(y):.1f}" for i, y in enumerate(v))
        da = f' stroke-dasharray="{dash}"' if dash else ""
        s.add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}"{da}/>')
        labels.append([Y(v[-1]), f"{k}: {v[-1]/1000:,.1f}k", col if k != "Buy" else GREY])
    labels.sort()
    for i in range(1, len(labels)):                       # keep end labels 18 px apart
        labels[i][0] = max(labels[i][0], labels[i - 1][0] + 18)
    for y, t, col in labels:
        s.text(x1 + 12, y, t, 11.5, col, 600, "start")
    return s, vals


if __name__ == "__main__":
    import json
    routes = json.loads(Path("/home/claude/work/p1/routes.json").read_text())
    f1 = fig_routes(); f2 = fig_tree(); f3, vals = fig_cash(routes)
    for name, f in (("fig1", f1), ("fig2", f2), ("fig3", f3)):
        (OUT / f"{name}.svg").write_text(strip_title(f.render()))
    print("ok")
