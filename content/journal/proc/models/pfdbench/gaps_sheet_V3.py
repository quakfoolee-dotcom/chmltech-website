"""What the six runs drew at the two deliberate gaps (P7 reflux drum outlet, P8 crystal separation), drawn as
engineering-sheet details with the pfd_sheet_V3 kit (Vol. 106, Issue 38, Figure 3). V3.

Each panel is checked against the agents' JSON below: the runs listed under a panel must have drawn exactly the
reflux-drum outlets that panel shows (P7), and every run must send the crystallizer outlet straight to the dryer and
add no separator (P8). Writes gaps_sheet_V3.drawio and .svg.
Usage: python gaps_sheet_V3.py <out_dir>
Changelog: V3.4 (Dec 2026) title and legend say 'description' (the paper's term) instead of 'brief'; legend says what the
colours mean in the agents' files (labelled as assumed or not); V3 (Dec 2026) first sheet-style version, replacing the matplotlib block sketch.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pfd_sheet_V3 import Sheet, SERVICE

ORANGE, GREY, NAVY = "#D35400", "#666666", "#1B1F24"
RUNS = ["haiku_r1", "haiku_r2", "sonnet_r1", "sonnet_r2", "opus_r1", "opus_r2"]
NICE = {"haiku_r1": "Haiku run 1", "haiku_r2": "Haiku run 2", "sonnet_r1": "Sonnet run 1",
        "sonnet_r2": "Sonnet run 2", "opus_r1": "Opus run 1", "opus_r2": "Opus run 2"}


def load(run, pid):
    return json.load(open(os.path.join(HERE, "answers", run, pid + ".json"), encoding="utf-8"))


def drum_outlets(pk):
    """Kinds of stream leaving the reflux drum: 'reflux' (back to the stripper) and/or 'product' (to battery limit)."""
    tag = {u["name"]: u["tag"] for u in pk["units"]}
    drum = tag["Reflux drum"]
    col = next(u["tag"] for u in pk["units"] if u["name"].startswith("Stripper"))
    out = set()
    for s in pk["streams"]:
        if s["from"] == drum:
            out.add("reflux" if s["to"] == col else "product" if s["to"] == "BL" else s["to"])
    return frozenset(out)


# ---- check the panels against the data ----
P7 = {r: drum_outlets(load(r, "P7")) for r in RUNS}
PANELS = [frozenset(), frozenset({"product"}), frozenset({"reflux", "product"})]
WHO = [[r for r in RUNS if P7[r] == k] for k in PANELS]
assert sum(map(len, WHO)) == 6, P7
for r in RUNS:                     # every drawn drum outlet is labelled as assumed in the agent's file (orange lines)
    pk = load(r, "P7"); drum = {u["name"]: u["tag"] for u in pk["units"]}["Reflux drum"]
    assert all("assumed" in s.get("description", "").lower() for s in pk["streams"] if s["from"] == drum), r
for r in RUNS:
    pk = load(r, "P8"); tag = {u["name"]: u["tag"] for u in pk["units"]}
    cr, dr = tag["Cooling crystallizer"], tag["Rotary dryer"]
    assert any(s["from"] == cr and s["to"] == dr for s in pk["streams"]), r
    assert not any(k in u["name"].lower() for u in pk["units"] for k in ("filter", "centrifuge", "separator")), r
    assert any(("filter" in q.lower() or "centrifuge" in q.lower() or "separation" in q.lower()) for q in pk["open_questions"]), r

W, H = 1200, 610
sh = Sheet(W, H)
sh.rect(6, 6, W - 12, H - 12, fill="#FFFFFF", stroke="#000000", sw=1.2)
sh.rect(12, 12, W - 24, H - 24, fill="none", stroke="#000000", sw=0.7)
sh.text(28, 20, ["WHAT THE SIX RUNS DREW WHERE THE DESCRIPTION WAS SILENT"], size=17, anchor="start", color=NAVY, halo=False)
sh.text(28, 46, ["P7 acetone recovery: reflux drum outlets not described  ·  P8 sodium sulfate: no crystal separation named"],
        size=11.5, anchor="start", color="#444444", halo=False)
sh.line([(12, 74), (W - 12, 74)], "#000000", 0.7)

D = dict(ds=24, dfs=10)
FS = 11.5          # call-out size


def panel_box(x, w, letter, title):
    sh.rect(x, 86, w, 432, fill="none", stroke="#9AA5B1", sw=0.8)
    sh.text(x + 12, 94, [letter + "   " + title], size=13.5, anchor="start", color=NAVY, halo=False)


def stripper(cx, top, h=210, w=50):
    sh.vessel(cx, top, w, h)
    for i in range(1, 9):                      # trays, alternating downcomers
        y = top + 26 + i * (h - 52) / 9
        a, b = (cx - w / 2, cx + w / 2 - 12) if i % 2 else (cx - w / 2 + 12, cx + w / 2)
        sh.line([(a, y), (b, y)], "#333333", 1.0)


def p7_panel(x, k):
    w = 280
    title = ["Drum outlet left out", "Product only", "Reflux and product"][k]
    panel_box(x, w, "abc"[k], title)
    sx, cx, dx = x + 94, x + 196, x + 150      # stripper centre, condenser centre, drum left
    stripper(sx, 200)
    sh.exchanger(cx, 170, r=20)
    sh.hdrum(dx, 300, 100, 40, dome=False, tubes=False)
    sh.offpage(x + 10, 222, 40, 24, "east", "process", [""])
    sh.text(x + 10, 192, ["Rich water", "from E-101"], size=9.5, anchor="start", halo=False)
    sh.stream([(x + 50, 234), (sx - 25, 234)], "process")
    sh.stream([(sx, 200), (sx, 170), (cx - 20, 170)], "process", "S9", at=1, **D)
    sh.stream([(cx, 190), (cx, 262), (cx, 298)], "process", "S10", at=1, **D)
    sh.stream([(sx, 410), (sx, 432)], "process")
    sh.offpage(sx - 13, 432, 26, 34, "south", "process", [""])
    sh.text(sx + 20, 438, ["Lean water", "to E-101"], size=10, anchor="start", halo=False)
    if k >= 1:
        sh.stream([(dx + 70, 340), (dx + 70, 392)], "assumed", "S11" if k == 1 else "S12", at=0, **D)
        sh.offpage(dx + 57, 392, 26, 34, "south", "assumed", [""])
        sh.text(dx + 70, 430, ["ACETONE PRODUCT", "ASSUMED"], size=10, color=ORANGE, halo=False)
    if k == 2:
        sh.stream([(dx, 320), (sx + 25, 320)], "assumed", "S11", at=0, **D)
        sh.text((dx + sx + 25) / 2, 334, ["REFLUX", "ASSUMED"], size=10, color=ORANGE)
    if k == 0:
        sh.rect(dx + 42, 356, 78, 54, fill="none", stroke=ORANGE, sw=1.4, r=10, dash="5 4")
        sh.text(dx + 81, 360, ["?", "NO OUTLET", "DRAWN"], size=10, color=ORANGE, halo=False)
    sh.callout(cx - 28, 118, "E-103", "Condenser", anchor="end", size=FS)
    sh.callout(cx - 10, 208, "V-101", "Reflux\ndrum", anchor="end", size=FS)
    sh.callout(sx + 34, 372, "C-102", "Stripper", anchor="start", size=FS)
    sh.text(x + 12, 484, [", ".join(NICE[r] for r in WHO[k])], size=11.5, anchor="start", color=GREY, halo=False)


def p8_panel(x):
    w = 288
    panel_box(x, w, "d", "Crystals drawn straight to dryer")
    vx, dl = x + 82, x + 150                    # crystallizer centre, dryer left
    sh.vessel(vx, 186, 60, 150, liquid=0.6)
    sh.line([(vx, 160), (vx, 300)], "#333333", 1.4)                      # agitator shaft
    sh.line([(vx - 18, 300), (vx + 18, 300)], "#333333", 2.2)            # impeller
    sh.rect(vx - 7, 150, 14, 12, fill="#F4F6F9", stroke="#333333", sw=1.2)   # drive
    sh.offpage(x + 8, 222, 36, 24, "east", "process", [""])
    sh.text(x + 8, 192, ["S6 from", "E-101"], size=9.5, anchor="start", halo=False)
    sh.stream([(x + 44, 234), (vx - 30, 234)], "process")
    # rotary dryer: inclined drum with riding rings
    sh.begin(dl - 2, 358, 120, 44)
    sh.rect(dl, 362, 116, 36, fill="#F4F6F9", stroke="#333333", sw=1.66, r=6)
    for rx in (dl + 24, dl + 92):
        sh.rect(rx - 4, 358, 8, 44, fill="#FFFFFF", stroke="#333333", sw=1.2)
    sh.end()
    sh.stream([(vx, 336), (vx, 380), (dl, 380)], "process", "S7", at=1, **D)
    sh.stream([(dl + 104, 398), (dl + 104, 428)], "process")
    sh.offpage(dl + 91, 428, 26, 34, "south", "process", [""])
    sh.text(dl + 86, 438, ["Product", "bin"], size=10, anchor="end", halo=False)
    # where a separator belongs
    sh.line([(vx + 34, 380), (vx + 34, 412)], ORANGE, 1.4, "4 3", svg_dash="5 4")
    sh.rect(vx - 18, 412, 104, 44, fill="#FFFFFF", stroke=ORANGE, sw=1.4, r=8, dash="5 4")
    sh.text(vx + 34, 414, ["FILTER OR", "CENTRIFUGE?"], size=10.5, color=ORANGE, halo=False)
    sh.callout(vx + 38, 190, "CR-101", "Cooling\ncrystallizer", anchor="start", size=FS)
    sh.callout(dl + 58, 318, "D-101", "Rotary dryer", size=FS)
    sh.text(x + 12, 484, ["All six runs; each flagged it", "in open_questions"], size=11.5, anchor="start", color=GREY, halo=False)


for k in range(3):
    p7_panel(24 + k * 288, k)
p8_panel(24 + 3 * 288)

# ---- legend and notes ----
sh.rect(24, 530, 1152, 64, fill="#FFFFFF", stroke="#000000", sw=0.7)
for i, (svc, lab) in enumerate([("process", "Stream not labelled as assumed"), ("assumed", "Stream labelled as assumed by the agent")]):
    col, sw_, sd, dd = SERVICE[svc]
    y = 548 + i * 20
    sh.line([(36, y), (72, y)], col, sw_, dd, svg_dash=sd)
    sh.text(80, y - 8, [lab], size=10.5, anchor="start", halo=False)
sh.line([(400, 548), (436, 548)], ORANGE, 1.4, "4 3", svg_dash="5 4")
sh.text(444, 540, ["Missing unit: flagged as an open question, not drawn"], size=10.5, anchor="start", halo=False)
sh.diamond(418, 568, "S9", s=22, fs=9.5)
sh.text(444, 560, ["Stream number (the agents' ids)"], size=10.5, anchor="start", halo=False)
sh.text(790, 538, ["Tags are those most runs used. Haiku run 1 numbered P7 as",
                   "C-103, E-105, V-106. Pumps, utilities and the absorber side",
                   "are not shown. Arrow boxes are battery limits or off-detail."], size=10.5, anchor="start", halo=False)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else HERE
    open(os.path.join(out, "gaps_sheet_V3.drawio"), "w", encoding="utf-8").write(sh.to_drawio("Gap handling P7 P8"))
    open(os.path.join(out, "gaps_sheet_V3.svg"), "w", encoding="utf-8").write(sh.to_svg())
    print("panels checked:", {"abc"[k]: WHO[k] for k in range(3)})
