"""M5 (ammonia synthesis loop) drawn as an engineering PFD sheet with a stream table, from one agent's answer
(Chmltech Online Journal, Vol. 106, Issue 39, Figure 1). V1. Uses the pfd_sheet_V3 kit of Issue 38.

The stream table prints the agent's own flows unchanged; a last row marks each stream whose flows all agree with the
reference within the scorer's tolerance. Writes M5_sheet_V1.drawio and .svg.
Usage: python m5_sheet_V1.py <answer.json> <run label> <out_dir>
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "pfdbench")); sys.path.insert(0, HERE)
from pfd_sheet_V3 import Sheet, SERVICE
import importlib.util as _u; _sp = _u.spec_from_file_location("meb_score", os.path.join(HERE, "score_V1.py")); S = _u.module_from_spec(_sp); _sp.loader.exec_module(S)

ans_path, label, out = sys.argv[1], sys.argv[2], sys.argv[3]
A = json.load(open(ans_path, encoding="utf-8")); REF = S.REF["M5"]
COMPS = ["H2", "N2", "NH3", "Ar", "CH4"]; SIDS = ["S1", "S2", "S3", "S4", "S5", "S6", "S7"]
ok = {s: all(abs(A["streams"][s][c] - REF["streams"][s][c]) <= max(S.TOL_FLOW * abs(REF["streams"][s][c]), S.ABS_FLOW) for c in COMPS) for s in SIDS}

sh = Sheet(1600, 900)
sh.frame("M5  ·  AMMONIA SYNTHESIS LOOP  ·  MASS BALANCE",
         f"Conceptual PFD with the stream table returned by {label}  |  benchmark problem M5  |  flows in kmol/h",
         ["Chmltech Online Journal, Vol. 106, Issue 39"])
D = dict(ds=34, dfs=11)

# ---- equipment ----
sh.junction(330, 300, r=6)                                          # M-101 mixer
sh.vessel(560, 200, 80, 250, bed=[(0.12, 0.42), (0.55, 0.85)])      # R-101 converter, 200-450
sh.exchanger(760, 300, r=26)                                        # cooling (not a numbered unit)
sh.vessel(960, 230, 90, 190, liquid=0.3)                            # V-101 separator, 230-420
sh.junction(1180, 160, r=6)                                         # X-101 splitter

# ---- battery limits ----
sh.offpage(40, 281, 140, 38, "east", "process", ["Fresh syngas"])
sh.offpage(943, 470, 34, 48, "south", "process", ["Liquid NH3", "product"], (990, 480, "start"))
sh.offpage(1420, 141, 140, 38, "east", "fuel", ["Purge to fuel"])

# ---- streams ----
sh.stream([(180, 300), (324, 300)], "process", "S1", at=0, **D)
sh.stream([(336, 300), (460, 300), (460, 180), (560, 180), (560, 200)], "process", "S2", at=0, **D)
sh.stream([(560, 450), (560, 490), (660, 490), (660, 300), (734, 300)], "process", "S3", at=1, **D)
sh.stream([(786, 300), (915, 300)], "process")
sh.stream([(960, 420), (960, 470)], "process", "S4", at=0, ds=30, dfs=10)
sh.stream([(960, 230), (960, 160), (1174, 160)], "process", "S5", at=1, **D)
sh.stream([(1186, 160), (1420, 160)], "fuel", "S6", at=0, **D)
sh.stream([(1180, 166), (1180, 560), (330, 560), (330, 306)], "process", "S7", at=1, **D)

# ---- call-outs ----
sh.callout(300, 320, "M-101", "Mixer", anchor="end", size=12)
sh.callout(515, 330, "R-101", "Ammonia\nconverter", anchor="end", size=12)
sh.callout(760, 336, "", "Cooling and\ncondensing", size=10.5)
sh.callout(1020, 300, "V-101", "Ammonia\nseparator", anchor="start", size=12)
sh.callout(1200, 190, "X-101", "Purge\nsplitter", anchor="start", size=12)
sh.text(1188, 330, ["Recycle"], size=11, anchor="start")
sh.text(448, 196, ["N2 + 3 H2 → 2 NH3", "18% of N2 per pass"], size=11, anchor="end")

# ---- stream table ----
x0, y0, cw, rh = 40, 600, 146, 24
cols = ["Stream"] + SIDS
rows = [("H2", "H2"), ("N2", "N2"), ("NH3", "NH3"), ("Ar", "Ar"), ("CH4", "CH4"), ("Total", None)]
tw = 120 + cw * len(SIDS)
sh.rect(x0, y0, tw, rh * 8, fill="#FFFFFF", stroke="#000000", sw=0.8)
sh.rect(x0, y0, tw, rh, fill="#DCE6F2", stroke="none", sw=0)
for j, c in enumerate(cols):
    cx = x0 + 60 if j == 0 else x0 + 120 + cw * (j - 1) + cw / 2
    sh.text(cx, y0 + 3, [c], size=11.5, halo=False, color="#1B1F24")
for i, (lab, c) in enumerate(rows):
    y = y0 + rh * (i + 1)
    sh.line([(x0, y), (x0 + tw, y)], "#C9D3DE", 0.6)
    sh.text(x0 + 60, y + 4, [lab], size=11, halo=False)
    for j, s in enumerate(SIDS):
        v = A["streams"][s][c] if c else sum(A["streams"][s][k] for k in COMPS)
        sh.text(x0 + 120 + cw * j + cw - 14, y + 4, [f"{(0.0 if abs(v) < 0.05 else v):,.1f}"], size=11, anchor="end", halo=False)
y = y0 + rh * 7
sh.line([(x0, y), (x0 + tw, y)], "#C9D3DE", 0.6)
sh.text(x0 + 60, y + 4, ["vs reference"], size=10.5, halo=False)
for j, s in enumerate(SIDS):
    sh.text(x0 + 120 + cw * j + cw / 2, y + 4, ["agrees" if ok[s] else "differs"], size=10.5, halo=False, color="#1F7A3A" if ok[s] else "#C0392B")
for j in range(len(SIDS) + 1):
    xx = x0 + 120 + cw * j if j else x0 + 120
    sh.line([(xx, y0), (xx, y0 + rh * 8)], "#C9D3DE", 0.6)

# ---- notes and title block ----
sh.rect(1210, 600, 350, 192, fill="#FFFFFF", stroke="#000000", sw=0.8)
sh.text(1222, 606, ["NOTES"], size=10.5, anchor="start", halo=False)
sh.text(1222, 624, ["1. Flows are the agent's, unchanged.",
                    "2. Liquid S4 is pure NH3; vapour S5 holds",
                    "    2.0 mol% NH3.",
                    "3. Purge set so Ar + CH4 = 12.0 mol%",
                    "    of the converter feed S2.",
                    f"4. Purge fraction reported: {A['results']['purge_fraction']:.4f}",
                    f"    (reference {REF['results']['purge_fraction']:.4f}).",
                    "5. Compressor, preheater and cooler duties",
                    "    are outside this problem."], size=10.5, anchor="start", halo=False)

if __name__ == "__main__":
    open(os.path.join(out, "M5_sheet_V1.drawio"), "w", encoding="utf-8").write(sh.to_drawio("M5 ammonia loop"))
    open(os.path.join(out, "M5_sheet_V1.svg"), "w", encoding="utf-8").write(sh.to_svg())
    print("streams agreeing with reference:", sum(ok.values()), "of", len(ok))
