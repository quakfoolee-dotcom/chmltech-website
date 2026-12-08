"""Appendix A of Vol. 106, Issue 36: the eight benchmark processes drawn as engineering PFD sheets from the JSON returned by
Claude Haiku 5.5, run 2, with the pfd_sheet_V3 kit. V3.4.

P6 is drawn by p6_sheet_V3.py (Figure 1); this script draws P1-P5, P7 and P8. On every sheet the units, tags, names, stream
numbers and connections are the agent's; layout, symbols and line services are the author's. Before a sheet is written,
sheet_check_V3.CheckedSheet checks it against the agent's file: every stream id is drawn exactly once and nothing else;
each line starts on the symbol of the stream's source and ends on the symbol of its destination (or on a battery-limit
arrow), with the end points typed here by hand and the unit positions read from the symbols drawn; every unit is drawn
once and has one call-out showing its JSON name (line breaks only). Writes A<n>_<process>_sheet_V3.drawio and .svg.
Usage: python appendix_sheets_V3.py <out_dir>
Changelog: V3.4 (Dec 2026) drawing check made real (end points against unit positions, units and call-outs complete,
JSON names with line breaks only; A3 and A5 call-outs now show the full JSON names); A5 methanol product moved to the top of
the refining column; A3 note no longer calls the towers packed; V3.1 (Dec 2026) P7 and P8 drawings moved right to centre
them on the sheet; V3 (Dec 2026) first version.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pfd_sheet_V3 import Sheet, SERVICE
from sheet_check_V3 import CheckedSheet

TITLES = {n["id"]: n["title"] for n in json.load(open(os.path.join(HERE, "narratives_V1.json"), encoding="utf-8"))}
SVC_LABEL = {"process": "Process stream", "fuel": "Fuel or purge gas", "utility": "Water, steam, condensate", "gas": "Air, vent or flue gas", "assumed": "Assumed"}
D = dict(ds=30, dfs=9)


class Proc:
    def __init__(self, pid, fig):
        self.pid, self.fig = pid, fig
        self.pk = json.load(open(os.path.join(HERE, "answers", "haiku_r2", pid + ".json"), encoding="utf-8"))
        self.U = {u["tag"]: u["name"] for u in self.pk["units"]}
        self.S = {s["id"]: s for s in self.pk["streams"]}
        self.svcs = []
        self.sh = Sheet(1600, 900)
        self.c = CheckedSheet(self.sh, self.pk)
        self.sh.frame(f"{pid}  ·  {TITLES[pid].upper()}",
                      f"Conceptual PFD drawn from the flowsheet JSON returned by Claude Haiku 5.5 (run 2)  |  benchmark process {pid}  |  topology only: no flows or conditions",
                      ["Chmltech Online Journal, Vol. 106, Issue 36"])

    def u(self, tag, kind, *a, **k):
        self.c.unit(tag, kind, *a, **k)

    def st(self, sid, pts, svc, at=None, **kw):
        if svc not in self.svcs: self.svcs.append(svc)
        self.c.stream(sid, pts, svc, at=at, **{**D, **kw})

    def co(self, x, y, tag, anchor="middle", name=None):
        self.c.callout(x, y, tag, anchor=anchor, wrapped=name)

    def finish(self, notes, out):
        sh = self.sh
        if getattr(sh, "_shift", None) and (not sh.shifts or sh.shifts[-1][0] != sh._shift[0]): sh.shift_end()
        sh.rect(32, 800, 400, 84, fill="#FFFFFF", stroke="#000000", sw=0.8)
        sh.text(44, 806, ["LEGEND"], size=9.5, anchor="start", halo=False)
        for i, svc in enumerate(self.svcs[:4]):
            col, sw_, sd, dd = SERVICE[svc]
            y = 830 + (i % 2) * 14; x0 = 44 if i < 2 else 238
            sh.line([(x0, y), (x0 + 34, y)], col, sw_, dd, svg_dash=sd)
            sh.text(x0 + 42, y - 7, [SVC_LABEL[svc]], size=8.6, anchor="start", halo=False)
        sh.diamond(58, 868, "S1", s=24); sh.text(76, 861, ["Stream number (agent's id)"], size=8.6, anchor="start", halo=False)
        sh.text(238, 861, ["Arrow box = battery limit"], size=8.6, anchor="start", halo=False)
        sh.rect(444, 800, 640, 84, fill="#FFFFFF", stroke="#000000", sw=0.8)
        sh.text(456, 806, ["NOTES"], size=9.5, anchor="start", halo=False)
        base = [f"1. Units, tags, names, stream numbers and connections are those of the agent's JSON, unchanged ({len(self.U)} units, {len(self.S)} streams).",
                "2. Layout, symbols and line services were added by the author for this drawing; the benchmark asked for topology only."]
        sh.text(456, 822, base + [f"{i + 3}. {n}" for i, n in enumerate(notes)], size=8.6, anchor="start", halo=False)
        sh.rect(1096, 800, 472, 84, fill="#FFFFFF", stroke="#000000", sw=0.8)
        sh.text(1108, 806, [f"CHMLTECH ONLINE JOURNAL  ·  VOL. 106, ISSUE 36  ·  APPENDIX A, SHEET A{self.fig}"], size=9.5, anchor="start", halo=False)
        sh.text(1108, 824, [f"Benchmark {self.pid}: {TITLES[self.pid].lower()}"], size=12.75 if len(TITLES[self.pid]) < 40 else 11.5, anchor="start", color="#1B1F24", halo=False)
        sh.text(1108, 846, [f"Source: answers/haiku_r2/{self.pid}.json  ·  drawing kit pfd_sheet_V3", "Conceptual PFD  ·  rev. V3.4  ·  Vancouver, BC"], size=8.6, anchor="start", halo=False)
        n_streams, n_units = self.c.verify()
        name = f"A{self.fig}_{self.pid}_sheet_V3"
        open(os.path.join(out, name + ".drawio"), "w", encoding="utf-8").write(sh.to_drawio(f"{self.pid} haiku run 2"))
        open(os.path.join(out, name + ".svg"), "w", encoding="utf-8").write(sh.to_svg())
        return name, n_streams, n_units


def p1(out):
    P = Proc("P1", 1); sh = P.sh
    P.u("T-101", "tank", 220, 250, 100, 140); P.u("T-102", "tank", 220, 560, 100, 140)
    P.u("P-101", "pump", 410, 430); P.u("P-102", "pump", 410, 740)
    P.u("R-101", "agitated", 600, 260, 110, 200)                 # R-101 545-655 x 260-460
    P.u("P-103", "pump", 780, 500)
    P.u("F-101", "filterpress", 880, 340, 150, 70)               # F-101 880-1030 x 340-410
    P.u("T-103", "tank", 1180, 300, 100, 140)                    # T-103 1180-1280 x 300-440
    P.c.offpage(20, 281, 120, 38, "east", "process", ["Acidic effluent"])
    P.c.offpage(20, 571, 120, 38, "east", "process", ["Dry lime"])
    P.c.offpage(20, 641, 120, 38, "east", "utility", ["Service water"])
    P.c.offpage(938, 490, 34, 46, "south", "process", ["Filter cake", "to disposal"], (985, 500, "start"))
    P.c.offpage(1400, 401, 160, 38, "east", "process", ["Treated water to sewer"])
    P.st("S1", [(140, 300), (220, 300)], "process", at=0)
    P.st("S2", [(140, 590), (220, 590)], "process", at=0)
    P.st("S3", [(140, 660), (220, 660)], "utility", at=0)
    P.st("S4", [(270, 390), (270, 430), (392, 430)], "process", at=1)
    P.st("S5", [(410, 412), (410, 320), (545, 320)], "process", at=1)
    P.st("S6", [(270, 700), (270, 740), (392, 740)], "process", at=1)
    P.st("S7", [(410, 722), (410, 620), (600, 620), (600, 460)], "process", at=1)
    P.st("S8", [(655, 420), (720, 420), (720, 500), (762, 500)], "process", at=1)
    P.st("S9", [(780, 482), (780, 375), (880, 375)], "process", at=1)
    P.st("S10", [(955, 410), (955, 490)], "process", at=0)
    P.st("S11", [(1030, 375), (1180, 375)], "process", at=0)
    P.st("S12", [(1280, 420), (1400, 420)], "process", at=0)
    P.co(330, 255, "T-101", "start", "Effluent\nholding tank"); P.co(330, 565, "T-102", "start", "Lime slurry\ntank")
    P.co(410, 452, "P-101"); P.co(410, 762, "P-102"); P.co(780, 522, "P-103")
    P.co(665, 270, "R-101", "start", "Neutralization\nreactor"); P.co(955, 290, "F-101"); P.co(1230, 245, "T-103", name="Treated\nwater tank")
    return P.finish(["The three pumps are drawn because the description names them; filter cake and treated water leave at the battery limit."], out)


def p2(out):
    P = Proc("P2", 2); sh = P.sh
    P.u("T-101", "tank", 200, 420, 100, 140)                      # T-101
    P.u("E-101", "exchanger", 400, 470); P.u("E-102", "exchanger", 520, 470)  # E-101, E-102
    P.u("R-101", "agitated", 680, 390, 120, 210)                  # R-101 620-740 x 390-600
    P.u("T-102", "tank", 640, 660, 80, 90)                        # T-102 640-720 x 660-750
    P.u("C-101", "column", 680, 140, 60, 150, trays=4)            # C-101 650-710 x 140-290
    P.u("C-102", "column", 900, 300, 70, 320, trays=9)            # C-102 865-935 x 300-620
    P.u("C-103", "column", 1110, 220, 70, 340, trays=10)          # C-103 1075-1145 x 220-560
    P.u("T-103", "tank", 1280, 230, 90, 130)                      # T-103 1280-1370 x 230-360
    P.c.offpage(20, 431, 130, 38, "east", "process", ["Molasses"])
    P.c.offpage(20, 501, 130, 38, "east", "utility", ["Process water"])
    P.c.offpage(430, 681, 130, 38, "east", "process", ["Yeast"])
    P.c.offpage(480, 151, 120, 38, "east", "utility", ["Fresh water"])
    P.c.offpage(800, 136, 130, 38, "east", "gas", ["Vent to atmosphere"])
    P.c.offpage(883, 680, 34, 46, "south", "process", ["Stillage"], (930, 690, "start"))
    P.c.offpage(1430, 311, 140, 38, "east", "process", ["Ethanol shipped"])
    P.c.offpage(1430, 381, 140, 38, "east", "process", ["Fusel oil"])
    P.c.offpage(1430, 621, 140, 38, "east", "utility", ["Water bottoms"])
    P.st("S1", [(150, 450), (200, 450)], "process", at=0)
    P.st("S2", [(150, 520), (200, 520)], "utility", at=0)
    P.st("S3", [(300, 470), (378, 470)], "process", at=0)
    P.st("S4", [(422, 470), (498, 470)], "process", at=0)
    P.st("S5", [(542, 470), (620, 470)], "process", at=0)
    P.st("S6", [(560, 700), (640, 700)], "process", at=0)
    P.st("S7", [(680, 660), (680, 600)], "process", at=0)
    P.st("S8", [(665, 388), (665, 320), (665, 290)], "gas", at=0, ds=22)
    P.st("S11", [(695, 290), (695, 320), (695, 388)], "process", at=0, ds=22)
    P.st("S9", [(600, 170), (650, 170)], "utility", at=0, ds=26)
    P.st("S10", [(710, 155), (800, 155)], "gas", at=0)
    P.st("S12", [(740, 500), (865, 500)], "process", at=0)
    P.st("S13", [(900, 620), (900, 680)], "process", at=0)
    P.st("S14", [(900, 300), (900, 250), (1040, 250), (1040, 480), (1075, 480)], "process", at=1)
    P.st("S15", [(1110, 220), (1110, 180), (1250, 180), (1250, 260), (1280, 260)], "process", at=1)
    P.st("S16", [(1370, 330), (1430, 330)], "process", at=0)
    P.st("S17", [(1145, 400), (1430, 400)], "process", at=0)
    P.st("S18", [(1110, 560), (1110, 640), (1430, 640)], "utility", at=1)
    P.co(250, 570, "T-101"); P.co(400, 500, "E-101", name="Mash sterilizer\nheater"); P.co(520, 500, "E-102")
    P.co(750, 420, "R-101", "start"); P.co(720, 200, "C-101", "start"); P.co(730, 690, "T-102", "start")
    P.co(945, 330, "C-102", "start"); P.co(1155, 250, "C-103", "start", "Rectifying\ncolumn"); P.co(1380, 236, "T-103", "start", "Ethanol\nproduct tank")
    return P.finish(["Scrubber liquid S11 returns recovered ethanol to the fermenter: the recycle loop scored for this process."], out)


def p3(out):
    P = Proc("P3", 3); sh = P.sh
    P.u("C-101", "column", 230, 200, 60, 260, trays=0)                # C-101 200-260 x 200-460 (internals not drawn)
    P.u("K-101", "blower", 330, 240, r=24)                            # K-101
    P.u("H-101", "furnace_box", 420, 200, 160, 90)                    # H-101 420-580 x 200-290
    P.u("E-101", "hdrum", 640, 230, 120, 46)                          # E-101 640-760 x 230-276
    P.u("R-101", "vessel", 860, 180, 70, 200, bed=[(0.2, 0.8)])       # R-101 825-895 x 180-380
    P.u("E-102", "exchanger", 960, 420)                               # E-102
    P.u("C-102", "column", 1070, 200, 60, 260, trays=0)               # C-102 1040-1100
    P.u("R-102", "vessel", 1220, 180, 70, 200, bed=[(0.2, 0.8)])      # R-102 1185-1255
    P.u("C-103", "column", 1360, 200, 60, 260, trays=0)               # C-103 1330-1390
    P.u("T-101", "tank", 560, 600, 300, 80, liquid=0.65)              # T-101 560-860 x 600-680
    P.c.offpage(20, 381, 120, 38, "east", "gas", ["Atmospheric air"])
    P.c.offpage(483, 330, 34, 46, "north", "process", ["Molten sulfur"], (530, 345, "start"))
    P.c.offpage(638, 130, 34, 46, "south", "utility", ["Boiler feed water"], (630, 140, "end"))
    P.c.offpage(728, 130, 34, 46, "north", "utility", ["Steam export"], (772, 140, "start"))
    P.c.offpage(1440, 141, 130, 38, "east", "gas", ["Tail gas to stack"])
    P.c.offpage(643, 725, 34, 46, "north", "utility", ["Dilution water"], (600, 740, "end"))
    P.c.offpage(783, 730, 34, 46, "south", "process", ["Product acid", "to storage"], (830, 735, "start"))
    P.st("S1", [(140, 400), (200, 400)], "gas", at=0)
    P.st("S2", [(230, 200), (230, 170), (330, 170), (330, 216)], "process", at=1)
    P.st("S3", [(354, 240), (420, 240)], "process", at=0)
    P.st("S4", [(500, 330), (500, 290)], "process", at=0, ds=26)
    P.st("S5", [(580, 253), (640, 253)], "process", at=0, ds=26)
    P.st("S6", [(655, 176), (655, 231)], "utility", at=0, ds=24)
    P.st("S7", [(745, 231), (745, 176)], "utility", at=0, ds=24)
    P.st("S8", [(760, 253), (825, 253)], "process", at=0, ds=26)
    P.st("S9", [(860, 380), (860, 420), (938, 420)], "process", at=1)
    P.st("S10", [(982, 420), (1040, 420)], "process", at=0, ds=26)
    P.st("S11", [(1070, 200), (1070, 150), (1220, 150), (1220, 180)], "process", at=1)
    P.st("S12", [(1220, 380), (1220, 420), (1330, 420)], "process", at=1)
    P.st("S13", [(1360, 200), (1360, 160), (1440, 160)], "gas", at=1)
    P.st("S14", [(660, 725), (660, 680)], "utility", at=0, ds=26)
    P.st("S21", [(800, 680), (800, 730)], "process", at=0, ds=26)
    P.st("S16", [(230, 460), (230, 650), (560, 650)], "process", at=1)
    P.st("S15", [(600, 600), (600, 570), (285, 570), (285, 230), (260, 230)], "process", at=1)
    P.st("S18", [(1070, 460), (1070, 520), (760, 520), (760, 600)], "process", at=1)
    P.st("S17", [(700, 600), (700, 550), (1120, 550), (1120, 230), (1100, 230)], "process", at=2)
    P.st("S20", [(1360, 460), (1360, 665), (860, 665)], "process", at=1)
    P.st("S19", [(860, 630), (1410, 630), (1410, 230), (1390, 230)], "process", at=0)
    P.co(190, 250, "C-101", "end", "Drying\ntower"); P.co(318, 270, "K-101", "start", "Main\nblower"); P.co(530, 300, "H-101", "start", "Sulfur\nfurnace")
    P.co(700, 285, "E-101", name="Waste heat\nboiler"); P.co(905, 195, "R-101", "start", "First\nconverter stage"); P.co(960, 362, "E-102")
    P.co(1035, 470, "C-102", "end", "Intermediate\nabsorption tower"); P.co(1220, 430, "R-102", "middle", "Second\nconverter stage"); P.co(1420, 300, "C-103", "start", "Final\nabsorption tower")
    P.co(710, 610, "T-101", name="Acid circulation tank")
    return P.finish(["One acid tank T-101 serves all three towers: three acid loops (S15/S16, S17/S18, S19/S20).",
                     "Tower internals are not described and are not drawn; no gas reheat before the second converter stage is described."], out)


def p4(out):
    P = Proc("P4", 4); sh = P.sh
    P.u("M-101", "junction", 300, 300, r=6); P.u("K-101", "compressor", 420, 300); P.u("E-101", "exchanger", 560, 300)
    P.u("R-101", "vessel", 720, 200, 80, 260, bed=[(0.12, 0.42), (0.55, 0.85)])     # R-101 680-760 x 200-460
    P.u("E-102", "exchanger", 880, 400); P.u("V-101", "vessel", 1040, 250, 90, 200, liquid=0.3)  # V-101 995-1085 x 250-450
    P.u("X-101", "junction", 1240, 180, r=6)
    P.c.offpage(40, 281, 140, 38, "east", "process", ["Fresh syngas"])
    P.c.offpage(1023, 500, 34, 46, "south", "process", ["Liquid NH3", "to storage"], (1070, 510, "start"))
    P.c.offpage(1420, 161, 140, 38, "east", "fuel", ["Purge as fuel"])
    P.st("S1", [(180, 300), (294, 300)], "process", at=0)
    P.st("S3", [(306, 300), (396, 300)], "process", at=0)
    P.st("S4", [(444, 300), (538, 300)], "process", at=0)
    P.st("S5", [(582, 300), (640, 300), (640, 170), (720, 170), (720, 200)], "process", at=2)
    P.st("S6", [(720, 460), (720, 500), (820, 500), (820, 400), (858, 400)], "process", at=1)
    P.st("S7", [(902, 400), (995, 400)], "process", at=0)
    P.st("S8", [(1040, 450), (1040, 500)], "process", at=0, ds=26)
    P.st("S9", [(1040, 250), (1040, 180), (1234, 180)], "process", at=1)
    P.st("S10", [(1246, 180), (1420, 180)], "fuel", at=0)
    P.st("S2", [(1240, 186), (1240, 600), (300, 600), (300, 306)], "process", at=1)
    P.co(290, 320, "M-101", "end"); P.co(420, 332, "K-101", name="Circulator\ncompressor"); P.co(560, 330, "E-101", name="Converter\nfeed heater")
    P.co(670, 330, "R-101", "end", "Ammonia\nconverter"); P.co(880, 430, "E-102"); P.co(1095, 320, "V-101", "start", "Ammonia\nseparator")
    P.co(1260, 210, "X-101", "start", "Purge\nsplitter")
    return P.finish(["Recycle S2 returns separator vapour to the loop mixer; purge S10 bleeds the inerts."], out)


def p5(out):
    P = Proc("P5", 5); sh = P.sh
    P.u("K-101", "compressor", 230, 250); P.u("M-101", "junction", 340, 250, r=6); P.u("E-101", "exchanger", 480, 250, r=24)
    P.u("R-101", "vessel", 620, 160, 80, 240, bed=[(0.15, 0.85)])     # R-101 580-660 x 160-400
    P.u("K-102", "compressor", 800, 150, facing="west")               # K-102
    P.u("E-102", "exchanger", 780, 460); P.u("V-101", "vessel", 900, 300, 80, 180, liquid=0.3)   # E-102; V-101 860-940 x 300-480
    P.u("X-101", "junction", 1046, 200, r=6)
    P.u("V-102", "vessel", 900, 560, 70, 110, liquid=0.4)             # V-102 865-935 x 560-670
    P.u("C-101", "column", 1060, 500, 60, 180, trays=4)               # C-101 1030-1090 x 500-680
    P.u("C-102", "column", 1220, 470, 60, 230, trays=6)               # C-102 1190-1250 x 470-700
    P.u("C-103", "column", 1380, 470, 60, 230, trays=6)               # C-103 1350-1410 x 470-700
    P.u("X-102", "junction", 1380, 750, r=6)
    P.c.offpage(20, 231, 130, 38, "east", "process", ["Fresh syngas"])
    P.c.offpage(1180, 181, 130, 38, "east", "fuel", ["Purge as fuel"])
    P.c.offpage(1043, 410, 34, 46, "north", "fuel", ["Washed gas", "as fuel"], (1086, 418, "start"))
    P.c.offpage(1450, 381, 120, 38, "east", "process", ["Light ends"])
    P.c.offpage(1450, 431, 120, 38, "east", "process", ["Methanol product"])
    P.c.offpage(1450, 731, 120, 38, "east", "utility", ["Wastewater"])
    P.st("S1", [(150, 250), (206, 250)], "process", at=0, ds=26)
    P.st("S2", [(254, 250), (334, 250)], "process", at=0)
    P.st("S5", [(346, 250), (456, 250)], "process", at=0)
    P.st("S6", [(480, 226), (480, 130), (620, 130), (620, 160)], "process", at=1)
    P.st("S7", [(620, 400), (620, 430), (540, 430), (540, 250), (504, 250)], "process", at=2)
    P.st("S8", [(480, 274), (480, 460), (758, 460)], "process", at=1)
    P.st("S9", [(802, 460), (860, 460)], "process", at=0, ds=26)
    P.st("S10", [(900, 300), (900, 200), (1040, 200)], "process", at=1)
    P.st("S11", [(1052, 200), (1180, 200)], "fuel", at=0)
    P.st("S3", [(1046, 194), (1046, 150), (824, 150)], "process", at=1)
    P.st("S4", [(776, 150), (340, 150), (340, 244)], "process", at=1, ds=26)
    P.st("S12", [(900, 480), (900, 560)], "process", at=0)
    P.st("S13", [(935, 585), (990, 585), (990, 650), (1030, 650)], "process", at=1, ds=26)
    P.st("S15", [(1060, 500), (1060, 456)], "fuel", at=0, ds=24)
    P.st("S16", [(1380, 756), (1380, 780), (1110, 780), (1110, 520), (1090, 520)], "utility", at=1)
    P.st("S14", [(900, 670), (900, 730), (1170, 730), (1170, 600), (1190, 600)], "process", at=1)
    P.st("S17", [(1090, 660), (1190, 660)], "process", at=0)
    P.st("S18", [(1220, 470), (1220, 400), (1450, 400)], "process", at=1)
    P.st("S19", [(1220, 700), (1220, 740), (1300, 740), (1300, 620), (1350, 620)], "process", at=2, ds=26)
    P.st("S20", [(1380, 470), (1380, 450), (1450, 450)], "process", at=1, ds=22)   # overhead product (V3.4)
    P.st("S21", [(1380, 700), (1380, 744)], "utility", at=0, ds=24)
    P.st("S22", [(1386, 750), (1450, 750)], "utility", at=0, ds=22)
    P.co(230, 282, "K-101", name="Make-up\ncompressor"); P.co(330, 272, "M-101", "end", "Synthesis\nmixer")
    P.co(455, 284, "E-101", "end", "Feed-effluent\nexchanger"); P.co(670, 262, "R-101", "start", "Methanol\nconverter")
    P.co(800, 182, "K-102", name="Recycle\ncompressor"); P.co(780, 490, "E-102"); P.co(950, 330, "V-101", "start", "High-pressure\nseparator")
    P.co(1060, 215, "X-101", "start", "Purge\nsplitter"); P.co(855, 600, "V-102", "end", "Low-pressure\nflash drum"); P.co(1020, 470, "C-101", "end", "Methanol\nscrubber")
    P.co(1260, 478, "C-102", "start", "Topping\ncolumn"); P.co(1420, 580, "C-103", "start", "Refining\ncolumn"); P.co(1398, 767, "X-102", "start", "Water splitter")
    return P.finish(["Two recycles: synthesis gas through K-102 (S3, S4) and wash water from the refining column to the scrubber (S16).",
                     "E-101 exchanges heat between the converter feed (S5, S6) and the converter effluent (S7, S8)."], out)


def p7(out):
    P = Proc("P7", 7); sh = P.sh
    sh.shift_start(170)                              # centre the drawing on the sheet
    P.u("C-101", "column", 260, 220, 70, 300, trays=0)               # C-101 225-295 x 220-520 (internals not drawn)
    P.u("E-102", "exchanger", 420, 300)                              # E-102
    P.u("E-101", "exchanger", 520, 470)                              # E-101
    P.u("C-102", "column", 760, 220, 70, 300, trays=8)               # C-102 725-795
    P.u("E-103", "exchanger", 960, 180)                              # E-103
    P.u("V-101", "hdrum", 1000, 300, 120, 44, dome=False, tubes=False)   # V-101 1000-1120 x 300-344
    P.c.offpage(20, 461, 140, 38, "east", "gas", ["Off-gas with acetone"])
    P.c.offpage(20, 241, 140, 38, "east", "utility", ["Make-up water"])
    P.c.offpage(243, 130, 34, 46, "north", "gas", ["Cleaned gas", "to atmosphere"], (288, 136, "start"))
    P.st("S1", [(160, 480), (225, 480)], "gas", at=0)
    P.st("S2", [(160, 260), (225, 260)], "utility", at=0)
    P.st("S3", [(260, 220), (260, 176)], "gas", at=0, ds=26)
    P.st("S4", [(260, 520), (260, 560), (520, 560), (520, 492)], "process", at=1)
    P.st("S5", [(542, 470), (640, 470), (640, 300), (725, 300)], "process", at=2)
    P.st("S6", [(760, 520), (760, 580), (680, 580), (680, 410), (520, 410), (520, 448)], "process", at=3)
    P.st("S7", [(498, 470), (420, 470), (420, 322)], "process", at=0)
    P.st("S8", [(420, 278), (420, 250), (295, 250)], "process", at=1)
    P.st("S9", [(760, 220), (760, 180), (938, 180)], "process", at=1)
    P.st("S10", [(982, 180), (1060, 180), (1060, 298)], "process", at=1)
    sh.gapbox(1020, 370, 120, 56, ["NO OUTLET DRAWN", "(flagged as an", "open question)"])
    P.co(215, 300, "C-101", "end"); P.co(450, 290, "E-102", "start", "Lean water\ncooler"); P.co(548, 495, "E-101", "start", "Lean-rich\nexchanger")
    P.co(805, 350, "C-102", "start"); P.co(990, 122, "E-103", "start", "Overhead condenser"); P.co(1130, 300, "V-101", "start", "Reflux drum")
    return P.finish(["The description does not say where the reflux drum liquid goes; this run left the drum without an outlet and said so."], out)


def p8(out):
    P = Proc("P8", 8); sh = P.sh
    sh.shift_start(150)                              # centre the drawing on the sheet
    P.u("T-101", "tank", 180, 360, 100, 140)                         # T-101
    P.u("P-101", "pump", 330, 520)
    P.u("E-101", "evaporator", 480, 300, 90, 220)                    # E-101 435-525 x 300-520
    P.u("E-102", "exchanger", 660, 220)                              # E-102
    P.u("CR-101", "agitated", 700, 390, 70, 160)                      # CR-101 665-735 x 390-550
    P.u("D-101", "dryer", 860, 560, 140, 40)                         # D-101 860-1000 x 560-600
    P.u("T-102", "bin", 1130, 520, 80, 120)                          # T-102 1130-1210 x 520-640
    P.c.offpage(20, 391, 120, 38, "east", "process", ["Na2SO4 solution"])
    P.c.offpage(643, 300, 34, 46, "south", "utility", ["Condensate"], (690, 310, "start"))
    P.c.offpage(913, 650, 34, 46, "north", "gas", ["Hot air"], (960, 665, "start"))
    P.c.offpage(863, 454, 34, 46, "north", "gas", ["Moist air to", "atmosphere"], (855, 462, "end"))
    P.c.offpage(1153, 700, 34, 46, "south", "process", ["Product", "loaded out"], (1200, 708, "start"))
    P.st("S1", [(140, 410), (180, 410)], "process", at=0, ds=24)
    P.st("S2", [(230, 500), (230, 520), (312, 520)], "process", at=1)
    P.st("S3", [(330, 502), (330, 420), (435, 420)], "process", at=1)
    P.st("S4", [(480, 300), (480, 220), (638, 220)], "process", at=1)
    P.st("S5", [(660, 242), (660, 300)], "utility", at=0, ds=26)
    P.st("S6", [(480, 520), (480, 580), (600, 580), (600, 420), (665, 420)], "process", at=1)
    P.st("S7", [(700, 550), (700, 580), (860, 580)], "process", at=1)
    P.st("S8", [(930, 650), (930, 604)], "gas", at=0, ds=26)
    P.st("S9", [(880, 556), (880, 500)], "gas", at=0, ds=26)
    P.st("S10", [(1000, 580), (1130, 580)], "process", at=0)
    P.st("S11", [(1170, 640), (1170, 700)], "process", at=0, ds=26)
    sh.gapbox(735, 616, 120, 56, ["NO FILTER OR", "CENTRIFUGE NAMED", "(flagged)"])
    P.co(230, 318, "T-101"); P.co(330, 545, "P-101"); P.co(425, 330, "E-101", "end"); P.co(690, 196, "E-102", "start", "Surface\ncondenser")
    P.co(745, 398, "CR-101", "start", "Cooling\ncrystallizer"); P.co(900, 505, "D-101", "start"); P.co(1220, 530, "T-102", "start")
    return P.finish(["No solid-liquid separation is named between the crystallizer and the dryer; this run drew S7 straight to the dryer and flagged it."], out)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else HERE
    for fn in (p1, p2, p3, p4, p5, p7, p8):
        print("drawn and checked:", *fn(out))
