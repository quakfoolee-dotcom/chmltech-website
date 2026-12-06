"""Figure 1 for Vol. 106, Issue 32: (a) the paper's dropout test, (b) a handoff record (Section 7).

Icon-style schematic (people, background card, network, creations, judge), drawn from scratch.
Connectors are straight or right-angle; a line ends at the midpoint of its arrowhead's flat top.
"""
import math, os

SLUG = "mighty-models-terrible-teammates-a-review-and-critique-of-under-informing-in-multi-agent-ai"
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



RED, RFILL, GFILL = "#a93226", "#fbeeec", "#eef7f1"


def robot(x, y, color=BLUE, dash=False):
    d = ' stroke-dasharray="4 3"' if dash else ""
    add(f'<line x1="{x}" y1="{y - 22}" x2="{x}" y2="{y - 14}" stroke="{color}" stroke-width="1.6"{d}/>')
    add(f'<circle cx="{x}" cy="{y - 24}" r="2.6" fill="{color}"/>')
    add(f'<rect x="{x - 16}" y="{y - 14}" width="32" height="24" rx="6" fill="#fff" stroke="{color}" stroke-width="1.8"{d}/>')
    add(f'<circle cx="{x - 7}" cy="{y - 3}" r="3" fill="{color}"/><circle cx="{x + 7}" cy="{y - 3}" r="3" fill="{color}"/>')
    add(f'<rect x="{x - 12}" y="{y + 13}" width="24" height="14" rx="4" fill="#fff" stroke="{color}" stroke-width="1.8"{d}/>')


def bubble(x, y, w, h, lines, color=INK):
    add(f'<path d="M{x},{y} H{x + w} V{y + h} H{x + 26} L{x + 14},{y + h + 10} L{x + 16},{y + h} H{x} Z" fill="#fff" stroke="{color}" stroke-width="1.5"/>')
    for i, t in enumerate(lines):
        text(x + w / 2, y + 19 + i * 15, t, 11.5, 600 if i == 0 else 400, color)


def record(x, y, color=INK):
    add(f'<path d="M{x},{y} H{x + 118} L{x + 130},{y + 12} V{y + 118} H{x} Z" fill="#fff" stroke="{color}" stroke-width="1.6"/>')
    text(x + 62, y + 22, "Handoff record", 12.5, 700, color)
    for i, t in enumerate(["constraints (all 14)", "decisions so far", "open items", "next step"]):
        yy = y + 44 + i * 19
        add(f'<rect x="{x + 12}" y="{yy - 9}" width="10" height="10" rx="2" fill="none" stroke="{GREEN}" stroke-width="1.4"/>')
        add(f'<path d="M{x + 14},{yy - 4} l3,3 l5,-6" fill="none" stroke="{GREEN}" stroke-width="1.6"/>')
        text(x + 28, yy, t, 11, 400, color, anchor="start")


W, H = 1110, 440
add(f'<svg version="1.1" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">')
add(f'<rect width="{W}" height="{H}" fill="#fff"/>')
add(f'<line x1="520" y1="20" x2="520" y2="{H - 14}" stroke="#dde6f0" stroke-width="1.2"/>')

# ---------------- panel a: the paper's dropout test ----------------
text(20, 30, "a", 18, 700, anchor="start"); text(42, 30, "The paper's dropout test", 14, 600, anchor="start")
text(255, 58, "Agent A drops out after Round 2; the takeover sees the chat and its own rules, not A's", 11, 400, "#5a6b82")
for row, (y, lines, col, res, fill, sub) in enumerate([
        (110, ["Under-informing", "\u201call my rules pass\u201d", "about 2.5 of 7 rules"], RED, "61\u201365%", RFILL, "finish"),
        (290, ["Disclosing", "lists its rules", "5.6 to 7 of 7 rules"], GREEN, "94\u201399%", GFILL, "finish")]):
    robot(60, y + 30, BLUE, dash=True)
    text(60, y + 78, "Agent A", 11.5, 500, BLUE)
    bubble(110, y - 4, 150, 62, lines, col)
    arrow([(92, y + 30), (110, y + 30)], INK)
    arrow([(260, y + 30), (316, y + 30)], INK)
    robot(350, y + 30, BLUE)
    text(350, y + 78, "Takeover model", 11.5, 500, BLUE)
    arrow([(384, y + 30), (414, y + 30)], BLUE)
    boxed(414, y + 8, 92, 46, res, sub, col, fill)
text(260, 420, "Other-provider takeover completion, by average rules shared (paper's Fig. 4)", 11, 400, "#5a6b82")

# ---------------- panel b: handoff record ----------------
o = 530
text(o + 20, 30, "b", 18, 700, anchor="start"); text(o + 42, 30, "A handoff record (this review, Section 7)", 14, 600, anchor="start")
robot(o + 60, 120, BLUE); text(o + 60, 168, "Agent A", 11.5, 500, BLUE)
robot(o + 60, 300, BLUE); text(o + 60, 348, "Agent B", 11.5, 500, BLUE)
record(o + 150, 150)
arrow([(o + 94, 120), (o + 214, 120), (o + 214, 150)], INK)
arrow([(o + 94, 300), (o + 214, 300), (o + 214, 268)], INK)
text(o + 150, 112, "writes", 11, 400, "#5a6b82"); text(o + 150, 292, "writes", 11, 400, "#5a6b82")
boxed(o + 330, 60, 150, 46, "Orchestrator check", "every constraint listed?", INK)
arrow([(o + 280, 175), (o + 405, 175), (o + 405, 106)], INK)
robot(o + 405, 250, BLUE); text(o + 432, 254, "Takeover model", 11.5, 500, BLUE, anchor="start")
arrow([(o + 280, 248), (o + 387, 248)], BLUE)
boxed(o + 360, 320, 90, 44, "Finishes", "from the record", GREEN, GFILL)
arrow([(o + 405, 278), (o + 405, 320)], BLUE)
add(f'<rect x="{o + 20}" y="384" width="480" height="34" rx="6" fill="#fff8e6" stroke="#c08a1e" stroke-width="1.3"/>')
text(o + 260, 406, "Dropout drill: in testing, remove an agent mid-task; check the takeover finishes", 11, 500, "#7a5410")
add("</svg>")

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "fig1.svg"), "w", encoding="utf-8").write("".join(s))
print("wrote fig1.svg")
