"""Check the numbers of the valve paper (Chmltech Online Journal, Vol. 106, Issue 34) independently of summarise.py.

1. Recomputes the main results straight from the per-case files (post.json, status.json, case.json) with separate code,
   and compares them with the values the paper prints (its placeholders V, rounded as printed).
2. Lists every number typed by hand in the paper text (outside placeholders) with the source that backs it, and fails
   on any hand-typed number not in that list.
Usage: python3 verify_numbers.py   (exit status 1 on any failure)"""
import glob, importlib.util, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, "..", "..", "paper_v106_i34.py"))
RHO, PV, PC = 998.21, 2339.2, 22.064e6
FF = 0.96 - 0.28 * math.sqrt(PV / PC)
D = 0.0525; BETA = 0.5; DO = BETA * D
fails = []


def check(name, printed, value, d):
    want = f"{value:,.{d}f}"
    ok = printed == want
    print(f"{'ok  ' if ok else 'FAIL'} {name}: paper {printed}, recomputed {want}")
    if not ok: fails.append(name)


def case(n):
    c = os.path.join(HERE, "cases", n)
    return (json.load(open(os.path.join(c, "post.json"))), json.load(open(os.path.join(c, "status.json"))))


def kv(q, dp): return q * 3600 / math.sqrt(dp / 1e5 / (RHO / 999.1))


sp = importlib.util.spec_from_file_location("p32", PAPER); P = importlib.util.module_from_spec(sp); sp.loader.exec_module(P)
V = P.V

# 1a. orifice, medium mesh
po, so = case("orifice_m")
q = po["q_out"]; A = math.pi / 4 * DO ** 2; E = 1 / math.sqrt(1 - BETA ** 4)
check("orifice C (corner)", V["or_c"], q / (E * A * math.sqrt(2 * (po["p_corner_up"] - po["p_corner_dn"]) / RHO)), 4)
check("orifice C (D-D/2)", V["or_d"], q / (E * A * math.sqrt(2 * (po["p_D"] - po["p_D2"]) / RHO)), 4)
check("orifice loss ratio", V["or_loss"], (po["p1"] - po["p2"]) / (po["p_corner_up"] - po["p_corner_dn"]), 3)
check("orifice Kv", V["or_kv"], kv(q, po["p1"] - po["p2"]), 1)
check("orifice F_L single-phase", V["or_flsp"], math.sqrt((po["p1"] - po["p2"]) / (po["p1"] - po["p_vc_sec"])), 3)
check("orifice sigma_i", V["or_sig"], (po["p1"] - po["p_min"]) / (po["p1"] - po["p2"]), 2)

# 1b. trim, medium meshes (unsettled runs: the mean of the last four monitor points)
for lift in ("full", "half", "quarter"):
    pt, st = case(f"trim_{lift}_m")
    g = {k: (st[k + "_mean"] if not st["converged"] else pt[k]) for k in ("q_out", "p1", "p2", "p_min")}
    dp = g["p1"] - g["p2"]
    check(f"trim {lift} Kv", V[f"{lift}_kv"], kv(g["q_out"], dp), 1)
    check(f"trim {lift} sigma_i", V[f"{lift}_sig"], (g["p1"] - g["p_min"]) / dp, 2)

# 1c. F_L from the cavitating sweeps, by Eq. (3), with separate code
for kind, key, d in (("orifice_c", "oc_FL", 3), ("trim_full_c", "tc_FL", 2)):
    pts = []
    for c in glob.glob(os.path.join(HERE, "cases", f"cav_{kind}_500_*")):
        st = json.load(open(os.path.join(c, "status.json")))
        if st.get("finished"): pts.append(st)
    free = [p for p in pts if p["vapour_volume_mm3"] < 0.5]
    k_ = sum(kv(p["q_in"], p["p1"] - p["p2"]) for p in free) / len(free)
    qmax = max(p["q_in"] for p in pts)
    qch = sum(p["q_in"] for p in pts if p["q_in"] >= 0.99 * qmax) / len([p for p in pts if p["q_in"] >= 0.99 * qmax])
    p1 = sum(p["p1"] for p in pts) / len(pts)
    check(f"{kind} F_L (Eq. 3)", V[key], qch * 3600 / (k_ * math.sqrt((p1 - FF * PV) / 1e5 / (RHO / 999.1))), d)

# 1d. hand-method values
check("F_F", V["FF"], FF, 3)
check("IEC choked dp at 500 kPa(a), F_L 0.90 (kPa)", V["dp09_500"], 0.81 * (500e3 - FF * PV) / 1e3, 0)

# 1e. derived values added at completion
R = json.load(open(os.path.join(HERE, "results.json")))
TFm = R["trim"]["full"]["meshes"]
check("trim fine x at sigma_i", V["full_xfz_f"], 1 / TFm["f"]["sigma_i"], 2)
xs = [1 / R["trim"][l]["meshes"]["m"]["sigma_i"] for l in ("full", "half", "quarter")]
check("x range low", V["xfz_min"], min(xs), 2); check("x range high", V["xfz_max"], max(xs), 2)
check("trim K_v GCI Fs3 (%)", V["gci_tr_kv"].rstrip("%"), 300 * abs(TFm["f"]["kv"] - TFm["m"]["kv"]) / TFm["f"]["kv"], 1)
check("trim cav K_v vs steady (%)", V["tc_kvvs"].rstrip("%"), 100 * abs(R["trim"]["full"]["cav"]["kv"] / TFm["c"]["kv"] - 1), 1)

# 1b. revision after the red team: developed inlet, scheme check, matched-scheme F_L, friction between taps
OD = R["orifice_dev"]; ODf = OD["meshes"]["f"]; ISO_C = R["iso"]["C_corner"]
check("developed-inlet orifice C fine", V["od_c_f"], ODf["C_corner"], 4)
ex = OD["gci"]["C_corner"]["extrapolated"]
check("developed-inlet C extrapolated vs ISO (%)", V["od_cvs"].replace("−", "-").rstrip("%"), 100 * (ex / ISO_C - 1), 1)
SC = R["trim"]["full"]["scheme_check"]
check("scheme check K_v", V["sc_kv"], SC["kv"], 1)
check("scheme check sigma_i vs steady coarse (%)", V["sc_sigvs"].replace("+", "").rstrip("%"), 100 * (SC["sigma_i"] / TFm["c"]["sigma_i"] - 1), 0)
LLb = R["trim"]["full"]["cav_ll"]
check("matched-scheme F_L", V["ll_FL"], LLb["FL"], 3)
check("matched-scheme K_v", V["ll_kv"], LLb["kv"], 1)
check("matched-scheme choked flow", V["ll_qch"], LLb["q_choked"], 1)
check("trim single-phase F_L coarse", V["tr_flsp_c"], TFm["c"]["FL_sp"], 3)
check("trim single-phase F_L fine", V["tr_flsp_f"], TFm["f"]["FL_sp"], 3)
check("trim sigma_i GCI Fs3 (%)", V["gci_tr_sig"].rstrip("%"), 300 * abs(TFm["f"]["sigma_i"] - TFm["m"]["sigma_i"]) / TFm["f"]["sigma_i"], 1)
# confirmation pass: run-length term of the F_L budget, cavity reach, vapour end values
def _ext(pt):
    q = [h["q"] for h in pt["history"]]; d = [q[i] - q[i - 1] for i in range(len(q) - 4, len(q))]
    r_ = min(max((d[-1] / d[0]) ** (1 / 3), 0.0), 0.95); return (q[-1] + d[-1] * r_ / (1 - r_)) / pt["q_m3h"] - 1
_rl = max(_ext(pt) for pt in LLb["points"] if pt["name"] in LLb["plateau"])
check("run-length term (%)", V["FL_rl"].rstrip("%"), 100 * _rl, 1)
_up = R["trim"]["full"]["cav"]["FL"]; _mesh = abs(TFm["f"]["FL_sp"] / TFm["c"]["FL_sp"] - 1)
check("F_L band (%)", V["FL_band"].rstrip("%"), 100 * math.sqrt((abs(_up - LLb["FL"]) / 2 / LLb["FL"]) ** 2 + _mesh ** 2 + _rl ** 2), 1)
_reach = max(pt.get("vap_reach_D") or 0 for pt in R["trim"]["full"]["cav"]["points"] + LLb["points"])
check("trim cavity reach (D)", V["tap_reach"], _reach, 1); check("short of the tap (D)", V["tap_short"], 6 - _reach, 1)
_vp = [pt for pt in R["trim"]["full"]["cav"]["points"] if pt["vap_mm3"] >= 0.5]
check("first vapour, end value (cm3)", "43", _vp[0]["history"][-1]["vap"] / 1000, 0)
check("last run, end value (cm3)", "466", _vp[-1]["history"][-1]["vap"] / 1000, 0)
_fp = (0.790 * math.log(R["line"]["Re"]) - 1.64) ** -2
check("friction between the taps (velocity heads)", "0.14", 8 * _fp, 2)

HAND = {
    "60534": "standard number (IEC 60534)", "5167": "standard number (ISO 5167)", "1912": "OpenFOAM version v1912",
    "0.90": "IEC 60534-2-1 Table 2: F_L of a single-port contoured globe valve, flow to open", "0.80": "same, flow to close",
    "0.2": "SAMSON W01040: x_Fz of globe valves > 2 in. at 75% travel, lower end", "0.35": "same, upper end",
    "0.96": "IEC F_F equation", "0.28": "IEC F_F equation", "0.39": "Singhal et al. (2002) turbulent pressure fluctuation, 0.39 rho k",
    "1.6": "Schnerr-Sauer nuclei density used, 1.6e13 per m3", "10": "exponent of 1.6e13, and 'ten diameters' etc.",
    "13": "exponent", "2": "nuclei diameter 2 um; '2 in.'; two diameters", "40": "Schedule 40", 
    "5": "wedge angle 5 degrees; 5% inlet turbulence intensity", "500": "p1 = 500 kPa(a) of the cavitating runs (case.py)",
    "350": "highest p2 of the sweep (cavqueue arguments)", "0.06": "flow time of each cavitating run (case.py t_end)",
    "0.02": "averaging window (run_cav.py) and lowest vapour fraction drawn", "0.005": "write interval (case.py)",
    "0.0173": "vapour density at 20 degC (case.py RHO_V)", "0.3": "edge cell size on the medium mesh, mm (meshes.py f0)",
    "0.05": "convergence tolerance, % of the pressure drop (run.py)", "0.1": "mass balance tolerance, % (run.py)",
    "1,000": "convergence window, iterations (run.py)", "4,000": "iteration cap (run.py)", "2,000": "averaging window, iterations (run.py)",
    "12": "outlet length 12 D; at least 12 cells across the gap", "15": "rho_0 at 15 degC (IEC)", "1": "1 bar; one solver iteration; Eq. (1)",
    "0.5": "ISO 5167-2 uncertainty of C for 0.2 <= beta <= 0.6, % (k = 2)", "71": "ISO 5167-2 small-pipe limit, 71.12 mm",
    "6": "taps six diameters downstream", "3": "Eq. (3)", "4": "Eq. (4); four", "100": "% in text",
    "120": "Part 4 post: FV-104 pressure drop at rated flow, kPa", "473": "Part 4 post: FV-104 p1 at rated flow, kPa(a)",
    "291": "Part 4 post: FV-104 pressure drop at minimum flow, kPa", "212": "Part 4 post: lowest pressure at minimum flow, kPa(a)",
    "2.9": "Part 4 post: feed vapour pressure at 20 degC, kPa", "1½": "Part 4 post: FV-104 is a 1½-inch globe valve",
    "20": "water temperature, 20 degC (valve.py)", "8": "IEC 60534-8-4 part number", "95": "IAPWS-95 formulation",
    "4.1": "section number", "4.2": "section number", "4.3": "section number", "6.1": "section number", "6.2": "section number", "6.3": "section number",
    "75": "SAMSON W01040: the x_Fz range is for about 75% travel",
    "8,000": "iteration cap of the continued fine trim run (MAXIT=8000, run.py)",
    "0.14": "pipe friction between the taps: 8 D x Petukhov f at the line Re = 0.14 velocity heads (checked below)",
    "0.0625": "quarter lift as a fraction of the seat diameter", "0.125": "half lift", "0.25": "full lift (curtain area = seat area)",
}
body = P.BODY_T + " " + P.ABSTRACT_T
body = re.sub(r"<<\w+>>", " ", body)
body = re.sub(r"\[@[^\]]+\]", " ", body)
body = re.sub(r"\\[A-Za-z]+|\{[^{}]*\}", " ", body)            # TeX commands and groups
body = re.sub(r"(?m)^(FIG|CODE) \S+", " ", body)
body = re.sub(r"\b(fig\d-[a-z-]+|10\.\d{4,}[^\s]*|Vol\. 106|Issue \d+|Part \d|Section \d|Eqs?\. \(\d\)( and \(\d\))?|Table \d|Figure \d|\d\.\d (\w)|[0-9]{4}-[0-9]{2})\b", " ", body)
found = sorted(set(re.findall(r"(?<![\w.])(\d[\d,]*(?:\.\d+)?|1½)(?![\w])", body)))
for n in found:
    n0 = n.rstrip(".,")
    if n0 in HAND: print(f"hand {n0}: {HAND[n0]}")
    else: print(f"FAIL hand-typed number without a listed source: {n0}"); fails.append("hand " + n0)
print("PASS" if not fails else f"{len(fails)} failures: {fails}")
sys.exit(1 if fails else 0)
