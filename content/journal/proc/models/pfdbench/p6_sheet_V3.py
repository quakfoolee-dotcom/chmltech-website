"""P6 (hydrogen by steam methane reforming) drawn as an engineering PFD sheet from the JSON returned by Claude Haiku 5.5,
run 2 (Vol. 106, Issue 36, Figure 1). V3.

Units, tags, names, stream numbers and connections are taken from answers/haiku_r2/P6.json unchanged; the layout, symbols
and line services are the author's. The sheet is checked against the file before it is written: each stream's hand-typed
source and destination must equal the file's, and sheet_check_V3.CheckedSheet checks that every stream id is drawn exactly
once, that each line starts and ends on the symbols of those units (or on a battery-limit arrow), and that every unit is
drawn once with a call-out showing its JSON name (line breaks only). Writes P6_haiku_run2_sheet_V3.drawio and .svg.
Usage: python p6_sheet_V3.py <out_dir>
Changelog: V3.4 (Dec 2026) end points checked against unit positions (sheet_check_V3); drawing unchanged.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pfd_sheet_V3 import Sheet
from sheet_check_V3 import CheckedSheet

pk = json.load(open(os.path.join(HERE, "answers", "haiku_r2", "P6.json"), encoding="utf-8"))
U = {u["tag"]: u["name"] for u in pk["units"]}
S = {s["id"]: s for s in pk["streams"]}
drawn = {}


def st(sid, pts, service, src, dst, at=None):
    drawn[sid] = (src, dst); c.stream(sid, pts, service, at)


sh = Sheet(1600, 900)
sh.frame("P6  ·  HYDROGEN BY STEAM METHANE REFORMING",
         "Conceptual PFD drawn from the flowsheet JSON returned by Claude Haiku 5.5 (run 2)  |  benchmark process P6  |  topology only: no flows or conditions",
         ["Chmltech Online Journal, Vol. 106, Issue 36"])
c = CheckedSheet(sh, pk)

# ---- equipment ----
c.unit("X-101", "junction", 200, 430)                                           # X-101
c.unit("R-101", "vessel", 300, 350, 56, 150, bed=[(0.25, 0.78)])                # R-101 desulfurizer, 350-500
c.unit("M-101", "junction", 420, 300)                                           # M-101
c.unit("H-101", "reformer", 500, 330, 160, 230, stack_x=600, stack_w=30, stack_h=100)   # H-101 firebox 500-660 x 330-560
c.unit("E-101", "hdrum", 720, 497, 120, 46)                                     # E-101 process gas boiler, drum 720-840 x 497-543
c.unit("R-102", "vessel", 930, 440, 56, 160, bed=[(0.22, 0.8)])                 # R-102 HTS, 440-600
c.unit("E-102", "exchanger", 1030, 630)                                         # E-102 shift gas cooler
c.unit("V-101", "vessel", 1130, 430, 54, 150, liquid=0.28)                      # V-101 condensate separator, 430-580
c.unit("AD-101", "vessel", 1265, 370, 60, 210, bed=[(0.15, 0.45), (0.55, 0.85)]) # AD-101 PSA unit, 370-580
c.unit("M-102", "junction", 560, 720)                                           # M-102

# ---- battery limits ----
c.offpage(32, 411, 112, 38, "east", "fuel", ["Natural gas"])
c.offpage(403, 160, 34, 46, "south", "utility", ["Process steam"], (420, 132, "middle"))
c.offpage(598, 160, 34, 46, "north", "gas", ["Reformer flue gas", "to stack"], (615, 122, "middle"))
c.offpage(718, 160, 34, 46, "south", "utility", ["Boiler feed", "water"], (735, 122, "middle"))
c.offpage(813, 160, 34, 46, "north", "utility", ["Steam export"], (830, 132, "middle"))
c.offpage(613, 742, 34, 46, "north", "gas", ["Combustion air"], (656, 752, "start"))
c.offpage(1113, 640, 34, 46, "south", "utility", ["Process condensate"], (1156, 650, "start"))
c.offpage(1440, 321, 128, 38, "east", "process", ["Hydrogen product"])

# ---- streams (from the agent's JSON) ----
st("S1", [(144, 430), (195, 430)], "fuel", "BL", "X-101", at=0)
st("S2", [(205, 430), (272, 430)], "process", "X-101", "R-101", at=0)
st("S3", [(200, 435), (200, 720), (555, 720)], "fuel", "X-101", "M-102", at=1)
st("S4", [(300, 350), (300, 300), (415, 300)], "process", "R-101", "M-101", at=1)
st("S5", [(420, 206), (420, 295)], "utility", "BL", "M-101", at=0)
st("S6", [(425, 300), (540, 300), (540, 330)], "process", "M-101", "H-101", at=0)
st("S7", [(560, 715), (560, 562)], "fuel", "M-102", "H-101", at=0)
st("S9", [(615, 230), (615, 206)], "gas", "H-101", "BL")
st("S10", [(660, 520), (720, 520)], "process", "H-101", "E-101", at=0)
st("S11", [(735, 206), (735, 500)], "utility", "BL", "E-101", at=0)
st("S12", [(780, 473), (780, 440), (830, 440), (830, 206)], "utility", "E-101", "BL", at=2)
st("S13", [(840, 520), (870, 520), (870, 470), (902, 470)], "process", "E-101", "R-102", at=1)
st("S14", [(930, 600), (930, 630), (1008, 630)], "process", "R-102", "E-102", at=1)
st("S15", [(1052, 630), (1085, 630), (1085, 505), (1103, 505)], "process", "E-102", "V-101", at=1)
st("S16", [(1130, 580), (1130, 640)], "utility", "V-101", "BL", at=0)
st("S17", [(1130, 430), (1130, 400), (1235, 400)], "process", "V-101", "AD-101", at=1)
st("S18", [(1265, 370), (1265, 340), (1440, 340)], "process", "AD-101", "BL", at=1)
st("S8", [(630, 742), (630, 562)], "gas", "BL", "H-101", at=0)
st("S19", [(1265, 580), (1265, 720), (565, 720)], "fuel", "AD-101", "M-102", at=1)

# ---- call-outs ----
c.callout(190, 458, "X-101", anchor="end", wrapped="Natural gas\nsplitter")
c.callout(300, 508, "R-101")
c.callout(432, 262, "M-101", anchor="start")
c.callout(492, 400, "H-101", anchor="end")
c.callout(780, 552, "E-101")
c.callout(930, 398, "R-102", wrapped="High-temperature\nshift reactor")
c.callout(1030, 660, "E-102")
c.callout(1160, 588, "V-101", anchor="start", wrapped="Condensate\nseparator")
c.callout(1306, 470, "AD-101", anchor="start")
c.callout(470, 732, "M-102")

# ---- legend, notes, title block ----
sh.rect(32, 800, 400, 84, fill="#FFFFFF", stroke="#000000", sw=0.8)
sh.text(44, 806, ["LEGEND"], size=9.5, anchor="start", halo=False)
for i, (svc, lab) in enumerate([("process", "Process gas / hydrogen"), ("fuel", "Natural gas, fuel and PSA tail gas"), ("utility", "Steam, water, condensate"), ("gas", "Air and flue gas")]):
    col, sw_, sd, dd = __import__("pfd_sheet_V3").SERVICE[svc]
    y = 830 + i * 14 if i < 2 else 830 + (i - 2) * 14
    x0 = 44 if i < 2 else 238
    sh.line([(x0, y), (x0 + 34, y)], col, sw_, dd, svg_dash=sd)
    sh.text(x0 + 42, y - 7, [lab], size=8.6, anchor="start", halo=False)
sh.diamond(58, 868, "S1", s=24); sh.text(76, 861, ["Stream number (agent's id)"], size=8.6, anchor="start", halo=False)
sh.text(238, 861, ["Arrow box = battery limit"], size=8.6, anchor="start", halo=False)
sh.rect(444, 800, 640, 84, fill="#FFFFFF", stroke="#000000", sw=0.8)
sh.text(456, 806, ["NOTES"], size=9.5, anchor="start", halo=False)
sh.text(456, 822, ["1. Units, tags, names, stream numbers and connections are those of the agent's JSON, unchanged (10 units, 19 streams).",
                   "2. Layout, symbols and line services were added by the author for this drawing; the benchmark asked for topology only.",
                   "3. The PSA tail gas (S19) returning to the fuel mixer is the recycle loop scored for this process."], size=8.6, anchor="start", halo=False)
sh.rect(1096, 800, 472, 84, fill="#FFFFFF", stroke="#000000", sw=0.8)
sh.text(1108, 806, ["CHMLTECH ONLINE JOURNAL  ·  VOL. 106, ISSUE 36  ·  FIGURE 1"], size=9.5, anchor="start", halo=False)
sh.text(1108, 824, ["Benchmark P6: hydrogen by steam methane reforming"], size=12.75, anchor="start", color="#1B1F24", halo=False)
sh.text(1108, 846, ["Source: answers/haiku_r2/P6.json  ·  drawing kit pfd_sheet_V3", "Conceptual PFD  ·  rev. V3  ·  Vancouver, BC"], size=8.6, anchor="start", halo=False)

# ---- check the drawing against the agent's JSON ----
assert set(drawn) == set(S), set(S) ^ set(drawn)
for sid, (a, b) in drawn.items():
    assert (S[sid]["from"], S[sid]["to"]) == (a, b), sid
c.verify()

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else HERE
    open(os.path.join(out, "P6_haiku_run2_sheet_V3.drawio"), "w", encoding="utf-8").write(sh.to_drawio("P6 haiku run 2"))
    open(os.path.join(out, "P6_haiku_run2_sheet_V3.svg"), "w", encoding="utf-8").write(sh.to_svg())
    print("drawn and checked:", len(drawn), "streams,", len(U), "units")
