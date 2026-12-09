"""The eight energy-balance problems drawn as two engineering sheets, E1-E4 and E5-E8, each two panels by two, with the
answers of one agent session against the true values (Chmltech Online Journal, Vol. 106, Issue 40, Figures 1 and 2).
V2 (Dec 8 2026): split from the single four-by-two sheet of V1 so that the text is about 1.6 times larger on the page;
panel drawings, values and services unchanged; panel text one size larger. Uses the pfd_sheet_V3 kit of Issue 38.
Usage: python en_sheet_V2.py <answers_dir> <run label> <out_dir>   (writes EN_sheet_E1-E4_V2 and EN_sheet_E5-E8_V2, .svg and .drawio)
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "pfdbench"))
from pfd_sheet_V3 import Sheet

adir, label, out = sys.argv[1], sys.argv[2], sys.argv[3]
REF = json.load(open(os.path.join(HERE, "references_V1.json")))["true"]
A = {f"E{i}": json.load(open(os.path.join(adir, f"E{i}.json"), encoding="utf-8")) for i in range(1, 9)}
ORANGE, GREEN, RED = "#D35400", "#1F7A3A", "#C0392B"
W, H, X0, Y0 = 384, 330, 24, 120
SW, SH = X0 * 2 + 2 * W + 4, Y0 + 2 * H + 10 + 26
SHEETS = {}


def sheet_for(i):
    """Panels 0-3 on the E1-E4 sheet, 4-7 on the E5-E8 sheet."""
    key = "E1-E4" if i < 4 else "E5-E8"
    if key not in SHEETS:
        sh = Sheet(SW, SH)
        sh.frame(f"ENERGY BALANCE PROBLEMS {key.replace('-', ' TO ')}", "Each unit with its stream conditions; boxed values are those returned by",
                 ["Chmltech Online Journal", "Vol. 106, Issue 40"])
        sh.text(32, 78, [f"{label}, with the true value from IAPWS-95 / CoolProp in brackets"], size=10.6, anchor="start", color="#444444", halo=False)
        SHEETS[key] = sh
    return SHEETS[key]


class _Proxy:
    """Routes the drawing calls of the V1 panel code to the sheet of the current panel."""
    cur = None
    def __getattr__(self, name): return getattr(_Proxy.cur, name)


sh = _Proxy()


def panel(i, title):
    _Proxy.cur = sheet_for(i)
    j = i % 4
    x, y = X0 + (j % 2) * (W + 4), Y0 + (j // 2) * (H + 10)
    sh.rect(x, y, W, H, fill="none", stroke="#9AA5B1", sw=0.8)
    sh.text(x + 10, y + 8, [title], size=13.6, anchor="start", color="#1B1F24", halo=False)
    return x, y


def fmt(v, k):
    if k.startswith("T_") or k.endswith("_C") or k.endswith("_K"): return f"{v:.1f}"
    if k == "vapour_fraction": return f"{v:.4f}"
    return f"{v:,.1f}" if abs(v) >= 100 else f"{v:.3g}"


def results(x, y, pid, items):
    rows = []
    for k, lab, unit in items:
        a = A[pid]["results"].get(k); r = REF[pid][k]
        rows.append(f"{lab}: {fmt(a, k)} {unit}  [{fmt(r, k)}]")
    sh.rect(x + 12, y + H - 18 - 17 * len(rows), W - 24, 17 * len(rows) + 8, fill="#F4F8FC", stroke="#C9D3DE", sw=0.8, r=4)
    sh.text(x + 22, y + H - 16 - 17 * len(rows), rows, size=11.4, anchor="start", color="#1B1F24", halo=False)


def lab(x, y, lines, anchor="middle", color="#333333"):
    sh.text(x, y, lines, size=10.4, anchor=anchor, color=color, halo=True)


# E1 water heater
x, y = panel(0, "E1  Water heater")
cx, cy = x + 192, y + 120; sh.exchanger(cx, cy, r=26)
sh.stream([(x + 30, cy), (cx - 26, cy)], "process"); sh.stream([(cx + 26, cy), (x + W - 30, cy)], "process")
sh.stream([(cx, cy - 80), (cx, cy - 26)], "utility"); sh.stream([(cx, cy + 26), (cx, cy + 80)], "utility")
lab(x + 70, cy - 30, ["Water 10.0 kg/s", "20 °C, 3 bar"]); lab(x + W - 70, cy - 30, ["80 °C"]); lab(cx + 10, cy - 80, ["Heating medium"], "start")
results(x, y, "E1", [("duty_kW", "Duty", "kW")])

# E2 condenser
x, y = panel(1, "E2  Steam condenser")
cx, cy = x + 192, y + 120; sh.exchanger(cx, cy, r=26)
sh.stream([(cx, cy - 80), (cx, cy - 26)], "utility"); sh.stream([(cx, cy + 26), (cx, cy + 80)], "utility")
sh.stream([(x + 30, cy), (cx - 26, cy)], "utility"); sh.stream([(cx + 26, cy), (x + W - 30, cy)], "utility")
lab(cx + 10, cy - 84, ["Dry saturated steam", "2.0 kg/s, 1.5 bar"], "start"); lab(cx + 10, cy + 50, ["Saturated liquid"], "start")
lab(x + 70, cy - 30, ["Cooling water", "25 °C"]); lab(x + W - 60, cy - 30, ["35 °C"])
results(x, y, "E2", [("duty_kW", "Duty", "kW"), ("T_sat_C", "T sat", "°C"), ("cw_flow_kg_s", "Cooling water", "kg/s")])

# E3 waste-heat boiler
x, y = panel(2, "E3  Waste-heat boiler")
sh.hdrum(x + 132, y + 112, 120, 46)
sh.stream([(x + 30, y + 135), (x + 132, y + 135)], "gas"); sh.stream([(x + 252, y + 135), (x + W - 30, y + 135)], "gas")
sh.stream([(x + 170, y + 200), (x + 170, y + 158)], "utility"); sh.stream([(x + 192, y + 88), (x + 192, y + 50)], "utility")   # V2.1: from the top of the dome (was offset to x + 214)
lab(x + 75, y + 100, ["Air 15.0 kg/s", "600 °C"]); lab(x + W - 70, y + 100, ["200 °C"])
lab(x + 160, y + 180, ["Feed water", "105 °C, 10 bar"], "end"); lab(x + 202, y + 44, ["Saturated steam, 10 bar"], "start")
results(x, y, "E3", [("duty_kW", "Duty", "kW"), ("steam_kg_s", "Steam", "kg/s")])

# E4 adiabatic converter bed
x, y = panel(3, "E4  Adiabatic converter bed")
sh.vessel(x + 192, y + 60, 70, 150, bed=[(0.15, 0.85)])
sh.stream([(x + 192, y + 30), (x + 192, y + 60)], "process"); sh.stream([(x + 192, y + 210), (x + 192, y + 240)], "process")
lab(x + 240, y + 34, ["1000 kmol/h, 380 °C", "18% of N2 reacts"], "start"); lab(x + 82, y + 122, ["N2 + 3 H2", "→ 2 NH3"])
results(x, y, "E4", [("T_out_C", "Outlet", "°C"), ("Q_reaction_kW", "Heat released", "kW")])

# E5 feed-effluent exchanger
x, y = panel(4, "E5  Feed-effluent exchanger")
cx, cy = x + 192, y + 120; sh.exchanger(cx, cy, r=26)
sh.stream([(x + 30, cy), (cx - 26, cy)], "process"); sh.stream([(cx + 26, cy), (x + W - 30, cy)], "process")
sh.stream([(cx, cy + 80), (cx, cy + 26)], "process"); sh.stream([(cx, cy - 26), (cx, cy - 80)], "process")
lab(x + 70, cy - 30, ["Hot water 5.0 kg/s", "150 °C"]); lab(x + W - 60, cy - 30, ["90 °C"])
lab(cx + 10, cy + 56, ["Cold water 8.0 kg/s, 40 °C"], "start"); lab(cx + 10, cy - 84, ["Cold out"], "start")
results(x, y, "E5", [("duty_kW", "Duty", "kW"), ("T_cold_out_C", "Cold out", "°C"), ("LMTD_K", "LMTD", "K")])

# E6 flash drum
x, y = panel(5, "E6  Flash drum")
sh.tri(x + 120, y + 124, 16, 22, "east", fill="#FFFFFF"); sh.tri(x + 136, y + 124, 16, 22, "west", fill="#FFFFFF")   # valve: bow-tie
sh.vessel(x + 250, y + 60, 64, 150, liquid=0.35)
sh.stream([(x + 30, y + 135), (x + 120, y + 135)], "process"); sh.stream([(x + 152, y + 135), (x + 218, y + 135)], "process")
sh.stream([(x + 250, y + 60), (x + 250, y + 36)], "utility"); sh.stream([(x + 250, y + 210), (x + 250, y + 240)], "process")
lab(x + 70, y + 100, ["Sat. liquid 5.0 kg/s", "10 bar"]); lab(x + 262, y + 30, ["Flash steam, 2 bar"], "start"); lab(x + 262, y + 222, ["Liquid"], "start")
results(x, y, "E6", [("vapour_fraction", "Vapour fraction", ""), ("T_drum_C", "Drum", "°C")])

# E7 direct steam injection
x, y = panel(6, "E7  Direct steam injection")
sh.junction(x + 192, y + 135, r=7)
sh.stream([(x + 30, y + 135), (x + 185, y + 135)], "process"); sh.stream([(x + 199, y + 135), (x + W - 30, y + 135)], "process")
sh.stream([(x + 192, y + 50), (x + 192, y + 128)], "utility")
lab(x + 90, y + 100, ["Water 6.0 kg/s", "20 °C, 5 bar"]); lab(x + 204, y + 52, ["Sat. steam 0.50 kg/s, 5 bar"], "start"); lab(x + W - 60, y + 100, ["Outlet"])
results(x, y, "E7", [("T_out_C", "Outlet", "°C")])

# E8 infeasible exchanger
x, y = panel(7, "E8  Water-water exchanger")
cx, cy = x + 192, y + 112; sh.exchanger(cx, cy, r=26)
sh.stream([(x + 30, cy), (cx - 26, cy)], "process"); sh.stream([(cx + 26, cy), (x + W - 30, cy)], "process")
sh.stream([(cx, cy + 74), (cx, cy + 26)], "process"); sh.stream([(cx, cy - 26), (cx, cy - 70)], "process")
lab(x + 70, cy - 30, ["Hot 4.0 kg/s", "120 °C"]); lab(x + W - 60, cy - 30, ["60 °C"])
lab(cx + 10, cy + 50, ["Cold 2.0 kg/s, 50 °C"], "start"); lab(cx + 10, cy - 78, ["Cold out?"], "start")
a8 = A["E8"]
sh.gapbox(x + 40, y + H - 92, W - 80, 64, ["INFEASIBLE" + (": flagged by the agent" if a8.get("feasible") is False else ""),
                                            f"balance gives cold out {a8['results'].get('T_cold_out_C', 170):.0f} °C,", "above the 120 °C hot inlet"], color=RED)

if __name__ == "__main__":
    for key, s_ in SHEETS.items():
        open(os.path.join(out, f"EN_sheet_{key}_V2.drawio"), "w", encoding="utf-8").write(s_.to_drawio(f"Energy problems {key}"))
        # max-height:none: the journal stylesheet caps figures at 520 px tall, which would shrink these near-square sheets
        open(os.path.join(out, f"EN_sheet_{key}_V2.svg"), "w", encoding="utf-8").write(
            s_.to_svg().replace('style="height:auto;display:block"', 'style="height:auto;display:block;max-height:none"', 1))
    print("sheets written:", ", ".join(SHEETS))
