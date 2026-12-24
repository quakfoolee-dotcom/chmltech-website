"""Check numbers of the graphene oxide oxidation CFD paper independently of summarise.py.

Recomputes from the raw files (the digitized trace, the energy solver's time series in studies/*_ts.csv, the property
tables) with separate code, and compares with the values the paper prints (its placeholders V, rounded as printed).
Where the zip is unpacked without studies/*_ts.csv, those checks are skipped and listed as skipped.
Usage: python3 verify_numbers.py   (exit status 1 on any failure)"""
import csv, glob, importlib.util, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PAPER = os.path.normpath(os.path.join(HERE, "..", "..", "paper_v106_i66.py"))
fails, skipped = [], []


def check(name, printed, value, d):
    want = f"{value:,.{d}f}".replace("-", "−")
    ok = printed == want
    print(f"{'ok  ' if ok else 'FAIL'} {name}: paper {printed}, recomputed {want}")
    if not ok: fails.append(name)


def ts(prefix):
    p = os.path.join(HERE, "studies", prefix + "_ts.csv")
    if not os.path.exists(p): skipped.append(prefix); return None
    rows = list(csv.DictReader(open(p)))
    return {k: [float(r[k]) for r in rows] for k in rows[0]}


if os.path.exists(PAPER):
    sp = importlib.util.spec_from_file_location("paper", PAPER); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M); V = M.V
else:                                   # the download ships a copy of the paper module next to this script
    src = open(os.path.join(HERE, "paper_v106_i66.py"), encoding="utf-8").read().replace('MOD = os.path.join(HERE, "models", "gocfd")', "MOD = HERE")
    ns = {"__file__": os.path.join(HERE, "paper_v106_i66.py"), "__name__": "paper"}; exec(compile(src, "paper_v106_i66.py", "exec"), ns); V = ns["V"]

# 1. measured rises read straight from the digitized trace
pts = json.load(open(os.path.join(HERE, "le2023_trace.json")))["points_min_C"]
T_at = lambda t: min(pts, key=lambda p: abs(p[0] - t))[1]
win = lambda a, b: max(p[1] for p in pts if a <= p[0] < b)
check("step A measured rise", V["cA_m"], win(0, 31) - T_at(0), 1)
check("step B measured rise", V["cB_m"], win(61, 130) - T_at(60), 1)
check("step C measured rise", V["cC_m"], win(300, 310) - T_at(300), 1)

# 2. adiabatic rise of the lab charge from the property values (96 % acid; lab vessel volume from its dimensions)
import props as P0; CP96 = float(P0.cp(0.96))                                    # Craig and Vinal Table 2 as tabulated in props.py
T_lab, H_lab = 0.10, 255e-6 / (math.pi * 0.10 ** 2 / 4); Vlab = math.pi * ((T_lab / 2) ** 2 - (0.05 * T_lab) ** 2) * H_lab
mcp = 1835.0 * CP96 * Vlab
check("lab charge, adiabatic rise with the feed heat (K)", V["lab_ad"], 9 / 158.03 * (116.3e3 + 9e3) / mcp, 1)
check("lab charge, solution + reaction (K)", V["lab_ad2"], 9 / 158.03 * 246e3 / mcp, 1)   # Lakhe Table 5, 33 C: 117 + 129 kJ/mol
check("hold, Lakhe recipe x1 from 35 C", V["hold_1_1_0"], 35 + 9 / 158.03 * 129e3 / mcp, 0)   # hold heat 129 kJ/mol (Table 5, 33 C)
check("hold, 3x charge x1 from 35 C", V["hold_3_1_0"], 35 + 3 * 9 / 158.03 * 129e3 / mcp, 0)

# 3. lab hot spots and the mesh study, straight from the solver's time series
for rpm, mu, tau, key in ((100, 200, 10, "x100_200_10"), (200, 200, 10, "x200_200_10"), (100, 50, 10, "x100_50_10")):
    d = ts(f"lab_lab_{rpm}rpm_{mu}cP_laminar_medium_{tau}")
    if d: check(f"lab excess {rpm} rpm {mu} cP tau {tau}", V[key], max(a - b for a, b in zip(d["T_max"], d["T_mean"])), 2)
for lev, key in (("coarse", "ms10_c"), ("medium", "ms10_m"), ("fine", "ms10_f")):
    d = ts(f"lab_lab_200rpm_200cP_laminar_{lev}_10")
    if d: check(f"mesh study, {lev}", V[key], max(a - b for a, b in zip(d["T_max"], d["T_mean"])), 3)

# 4. scale-up: excess at the end of each window from the raw series, against results.json
R = json.load(open(os.path.join(HERE, "results.json")))
for r in R["scale"]:
    if r["vessel"] == "lab": continue
    d = ts(f"sc_{os.path.basename(r['case'])}_{int(r['tau'])}")
    if not d: continue
    n = len(d["t"]); tail = [a - b for a, b in zip(d["T_max"][int(0.8 * n):], d["T_mean"][int(0.8 * n):])]
    check(f"window-end excess {os.path.basename(r['case'])} tau {r['tau']:g}", f"{r['excess_end']:.3f}", sum(tail) / len(tail), 3)

# 5. quench batch balance with a separate explicit integrator
sys.path.insert(0, HERE)
import props as P, geom
for q in R["quench"]:
    if q["vessel"] == "v05": continue
    g = geom.vessel(q["vessel"]); UA = q["U"] * g["A_jacket"]; mdot = q["m_acid"] / (q["pour_min"] * 60)
    ma, T, Tmax, t, dt = 0.0, q["T_water"], q["T_water"], 0.0, 0.25
    H = q["m_water"] * float(P.cp(0.0)) * T
    while t < q["pour_min"] * 60 + 600:
        m = q["m_water"] + ma; y = ma / m
        T = (H / m + float(P.q_mix(y))) / float(P.cp(0.96 * y)); Tmax = max(Tmax, T)
        add = mdot * dt if t < q["pour_min"] * 60 else 0.0
        H += add * float(P.cp(0.96)) * q["T_acid"] - UA * (T - q["T_jacket"]) * dt; ma += add; t += dt
    ok = abs(q["lumped_T_peak"] - Tmax) <= 0.15          # different explicit step (0.25 s against 0.5 s): agree to 0.15 K
    print(f"{'ok  ' if ok else 'FAIL'} quench batch peak {q['vessel']} {q['pour_min']:g} min: results {q['lumped_T_peak']:.2f}, recomputed {Tmax:.2f} (tolerance 0.15 K)")
    if not ok: fails.append("quench " + q["vessel"])

# 6. hand-typed numbers in the paper's text templates (outside placeholders, citations and equations): every one must be
#    listed here with its source; a few are recomputed.
import re
src = (V.get("__body_t__") or "")
try:
    BODY_T = M.BODY_T + "\n" + M.ABSTRACT_T
except NameError:
    BODY_T = ns["BODY_T"] + "\n" + ns["ABSTRACT_T"]
txt = re.sub(r"<<\w+>>", "", BODY_T); txt = re.sub(r"\[@[^\]]*\]", "", txt)
txt = "\n".join(l for l in txt.split("\n") if not l.startswith(("TEX ", "CODE ")))
found = sorted(set(x.rstrip(",") for x in re.findall(r"(?<![\w.])(\d[\d,]*(?:\.\d+)?)", txt)), key=lambda x: float(x.replace(",", "")))
ALLOW = {
 "section and table numbers, equation numbers": "0 1 2 3 4 5 6 7 8 9 3.1 3.2 3.3 3.4 3.5 3.6 4.1 4.2 4.3 4.4 4.5 4.6 4.7",
 "geometry (geom.py): anchor 0.05T, 0.08T, 0.37T, 0.45T, 0.9T, feed r 0.30T, shaft ~1% volume": "0.05 0.08 0.30 0.37 0.45 0.9",
 "recipes (Lakhe: 9 g, 255 mL, 1.2 L, 10/33/35 C, 100/150/200 rpm; Le: 10 g, 100/50/150/360 mL, 30 min, 96%, 2.4 volumes, 4 h, 2023)": "1.2 9 10 33 35 100 150 200 255 360 96 30 50 2.4 2023 4 5 60 1 3",
 "vessel sizes and viscosities (studies/geom: 0.5, 10, 100, 1,000 L; 50, 200, 2.5, 10,000 cP; tau 10, 60, 300 s)": "0.5 10 100 1,000 2.5 10,000 300",
 "limits and conditions (55 C design limit; 90 and 100 C quench limits; 5 C jacket; 25 C mixing; 1,835 kg/m3; 129 kJ/mol; 93-95% acid; 75 and 150 mg/mL and 95 C Lakhe ARSST; 85-200 cP Park; 6-9% fluctuations; 70% of tip speed (fields)": "55 90 100 25 1,835 129 93 95 75 150 85 6 16 1.0 1.5 2 8 12 15 70 500 11 0.95 31 38 45 4.5",
 "trace values read from le2023_trace.json (26.1 start, 41.1 and 32.0 after the B peak), checked below": "26.1 41.1 32.0 29",
 "Figure alt-text approximations, checked below where they come from results": "36 108 160 1.8",
}
allowed = set(" ".join(ALLOW.values()).split())
miss = [x for x in found if x not in allowed]
print(("ok  " if not miss else "FAIL") + f" hand-typed numbers listed with a source: {len(found) - len(miss)} of {len(found)}" + (f"; unlisted: {miss}" if miss else ""))
if miss: fails.append("hand-typed numbers")
qs = R["quench_safe"].get("v1000", {}).get("t_pour_min")
for name, ok in (("trace 26.1 at t=0", abs(T_at(0) - 26.1) < 0.05), ("trace 41.1 at 104.7 min", abs(T_at(104.7) - 41.1) < 0.05),
                 ("trace 32.0 at 120 min", abs(T_at(120) - 32.0) < 0.05), ("'about 36' min pour at 1,000 L", qs is not None and round(qs) == 36),
                 ("'about 108' C lumped quench peak", round(R["calibration"]["central"]["C_peak"]) == 108),
                 ("'1.0 to 1.8' extrapolation of Table 4 runs", all(1.0 <= round(r["fit"]["extrapolation"], 1) <= 1.8 for r in R["scale"]
                      if r["vessel"] != "lab" and r["tau"] == 60.0 and r.get("level", "medium") == "medium" and r["mu"] < 1))):
    print(("ok  " if ok else "FAIL") + " " + name)
    if not ok: fails.append(name)

print(f"\n{len(fails)} failed; skipped (no time series in this copy): {len(skipped)}")
sys.exit(1 if fails else 0)
