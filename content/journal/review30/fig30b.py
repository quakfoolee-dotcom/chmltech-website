"""Figure 2 for Vol. 106, Issue 30: (a) the paper's test, (b) the operational test proposed in Section 6.

Icon-style schematic (people, background card, network, creations, judge), drawn from scratch.
Connectors are straight or right-angle; a line ends at the midpoint of its arrowhead's flat top.
"""
import math, os

SLUG = "can-ai-be-as-creative-as-humans-a-review-and-critique-of-relative-and-statistical-creativity"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", SLUG)
F = "Inter, 'DejaVu Sans', Arial, sans-serif"
INK, BLUE, GREY, SOFT, GREEN = "#1f2a3a", "#0b6fa4", "#8a97a8", "#eef4fa", "#1e7a4c"
s = []
add = s.append


def text(x, y, t, size=12, weight=400, fill=INK, anchor="middle", italic=False):
    st = ' font-style="italic"' if italic else ""
    add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{F}" font-size="{size}" font-weight="{weight}" fill="{fill}"{st}>{t}</text>')


def arrow(pts, color=INK, dash=False, w=1.6):
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1); dx, dy = (x2 - x1) / L, (y2 - y1) / L
    bx, by = x2 - 11 * dx, y2 - 11 * dy
    line = pts[:-1] + [(bx, by)]
    d = ' stroke-dasharray="5 4"' if dash else ""
    add(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in line)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"{d}/>')
    px, py = -dy, dx
    add(f'<polygon points="{x2:.1f},{y2:.1f} {bx + 6 * px:.1f},{by + 6 * py:.1f} {bx - 6 * px:.1f},{by - 6 * py:.1f}" fill="{color}"/>')


def person(x, y, sc=1.0, color=INK, dash=False):
    d = ' stroke-dasharray="3 3"' if dash else ""
    r = 9 * sc
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{color}" stroke-width="1.8"{d}/>')
    w, top, bot = 17 * sc, y + r + 3 * sc, y + r + 19 * sc
    add(f'<path d="M{x - w},{bot} Q{x - w},{top} {x},{top} Q{x + w},{top} {x + w},{bot} Z" fill="#fff" stroke="{color}" stroke-width="1.8"{d}/>')


def group(x, y, color=INK):
    person(x - 20, y + 4, 0.8, color); person(x + 20, y + 4, 0.8, color); person(x, y - 4, 0.95, color)


def card(x, y, color=INK):                       # background record: photo + lines
    add(f'<rect x="{x}" y="{y}" width="40" height="44" rx="4" fill="#fff" stroke="{color}" stroke-width="1.6"/>')
    add(f'<circle cx="{x + 12}" cy="{y + 13}" r="5" fill="none" stroke="{color}" stroke-width="1.4"/>')
    for i, yy in enumerate((y + 10, y + 16, y + 26, y + 32)):
        x0 = x + (21 if i < 2 else 7)
        add(f'<line x1="{x0}" y1="{yy}" x2="{x + 33}" y2="{yy}" stroke="{color}" stroke-width="1.4"/>')


def net(x, y, color=INK):                        # small neural network, centre (x, y)
    cols = [(-26, [-14, 0, 14]), (0, [-21, -7, 7, 21]), (26, [-14, 0, 14])]
    nodes = [[(x + cx, y + cy) for cy in ys] for cx, ys in cols]
    for a, b in zip(nodes, nodes[1:]):
        for p in a:
            for q in b:
                add(f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="{GREY}" stroke-width="0.9"/>')
    for col in nodes:
        for p in col:
            add(f'<circle cx="{p[0]}" cy="{p[1]}" r="4.6" fill="#fff" stroke="{color}" stroke-width="1.6"/>')


def doc(x, y, label, color=INK, dash=False, stack=False, w=104, h=44):
    d = ' stroke-dasharray="5 4"' if dash else ""
    def one(ox, oy, fill):
        add(f'<path d="M{ox},{oy} H{ox + w - 12} L{ox + w},{oy + 12} V{oy + h} H{ox} Z" fill="{fill}" stroke="{color}" stroke-width="1.6"{d}/>')
        add(f'<path d="M{ox + w - 12},{oy} V{oy + 12} H{ox + w}" fill="none" stroke="{color}" stroke-width="1.2"{d}/>')
    if stack:
        one(x + 8, y - 8, "#fff"); one(x + 4, y - 4, "#fff")
    one(x, y, SOFT if color == BLUE else "#fff")
    text(x + w / 2 - 4, y + h / 2 + 4, label, 12.5, 500, color)


def boxed(x, y, w, h, title, sub=None, color=INK, fill="#fff"):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{color}" stroke-width="1.4"/>')
    if sub:
        text(x + w / 2, y + h / 2 - 3, title, 12.5, 700, color); text(x + w / 2, y + h / 2 + 13, sub, 10.5, 400, color)
    else:
        text(x + w / 2, y + h / 2 + 4, title, 12.5, 700, color)


def cylinder(x, y, w, h, color=INK):
    rx, ry = w / 2, 7
    add(f'<path d="M{x},{y + ry} V{y + h - ry} A{rx},{ry} 0 0 0 {x + w},{y + h - ry} V{y + ry}" fill="#fff" stroke="{color}" stroke-width="1.6"/>')
    add(f'<ellipse cx="{x + rx}" cy="{y + ry}" rx="{rx}" ry="{ry}" fill="#fff" stroke="{color}" stroke-width="1.6"/>')


W, H = 1110, 430
add(f'<svg version="1.1" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">')
add(f'<rect width="{W}" height="{H}" fill="#fff"/>')
add(f'<line x1="486" y1="20" x2="486" y2="{H - 14}" stroke="#dde6f0" stroke-width="1.2"/>')

# ---------------- panel a: the paper's test ----------------
text(20, 30, "a", 18, 700, anchor="start"); text(42, 30, "The paper's test", 14, 600, anchor="start")
person(70, 96, 1.0, INK, dash=True)
text(70, 62, "Hypothetical creator", 11.5, 500)
card(50, 182); text(100, 200, "Background", 11.5, anchor="start"); text(100, 214, "<tspan font-style=\"italic\">I</tspan>[<tspan font-style=\"italic\">c</tspan>]", 11.5, anchor="start")
arrow([(70, 182), (70, 128)])          # card -> creator
arrow([(70, 226), (70, 268)], BLUE)     # card -> model
net(70, 300, BLUE); text(70, 345, "Model", 11.5, 500, BLUE)
doc(160, 82, "Creation", INK, dash=True)
doc(160, 278, "Creation", BLUE)
arrow([(98, 104), (160, 104)])
arrow([(104, 300), (160, 300)], BLUE)
boxed(300, 180, 96, 52, "Judge L", "same or not?")
arrow([(264, 104), (348, 104), (348, 180)])
arrow([(264, 300), (348, 300), (348, 232)], BLUE)
boxed(412, 186, 62, 40, "0 or 1", None, INK, "#fdf1ef")
arrow([(396, 206), (412, 206)])
text(243, 392, "One verdict per creator; novelty, value and", 11.5, 400, "#5a6b82")
text(243, 407, "diversity are not scored separately", 11.5, 400, "#5a6b82")

# ---------------- panel b: operational test ----------------
o = 500
text(o + 20, 30, "b", 18, 700, anchor="start"); text(o + 42, 30, "An operational test (this review, Section 6)", 14, 600, anchor="start")
group(o + 70, 96)
text(o + 70, 56, "Held-out creators", 11.5, 500); text(o + 70, 70, "(not in training data)", 10.5, 400, "#5a6b82")
card(o + 50, 182); text(o + 100, 200, "Same brief", 11.5, anchor="start"); text(o + 100, 214, "and context", 11.5, anchor="start")
arrow([(o + 70, 182), (o + 70, 126)])
arrow([(o + 70, 226), (o + 70, 268)], BLUE)
net(o + 70, 300, BLUE); text(o + 70, 345, "Model", 11.5, 500, BLUE)
doc(o + 160, 82, "Creations", INK, stack=True)
doc(o + 160, 278, "Creations", BLUE, stack=True)
arrow([(o + 104, 104), (o + 160, 104)])
arrow([(o + 104, 300), (o + 160, 300)], BLUE)
# blind panel
add(f'<rect x="{o + 290}" y="180" width="110" height="52" rx="6" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
for dx in (-22, 0, 22):
    add(f'<circle cx="{o + 345 + dx}" cy="196" r="5.5" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    add(f'<path d="M{o + 345 + dx - 9},{208} Q{o + 345 + dx},{200} {o + 345 + dx + 9},{208}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
text(o + 345, 225, "Blind panel", 11.5, 700)
arrow([(o + 268, 104), (o + 345, 104), (o + 345, 180)])
arrow([(o + 268, 300), (o + 345, 300), (o + 345, 232)], BLUE)
# training data
cylinder(o + 168, 356, 96, 44); text(o + 216, 386, "Training data", 11.5, 500)
# four separate measures
mx, mw, mh = o + 440, 160, 44
meas = [(118, "Fidelity", "panel cannot tell apart"), (176, "Value", "expert quality rating"),
        (258, "Diversity", "spread across prompts"), (340, "Novelty", "distance from training data")]
for y, t, sub in meas:
    boxed(mx, y, mw, mh, t, sub, GREEN, "#eef7f1")
cy = {t: y + mh / 2 for y, t, _ in meas}
arrow([(o + 400, 206), (o + 418, 206), (o + 418, cy["Fidelity"]), (mx, cy["Fidelity"])], GREEN)
arrow([(o + 400, 206), (o + 418, 206), (o + 418, cy["Value"]), (mx, cy["Value"])], GREEN)
arrow([(o + 272, 314), (o + 418, 314), (o + 418, cy["Diversity"]), (mx, cy["Diversity"])], BLUE)
arrow([(o + 264, 378), (o + 418, 378), (o + 418, cy["Novelty"]), (mx, cy["Novelty"])], INK)
text(mx + mw, 407, "Four measures, reported separately", 11.5, 400, "#5a6b82", anchor="end")
add("</svg>")

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "fig2.svg"), "w", encoding="utf-8").write("".join(s))
print("wrote fig2.svg")
