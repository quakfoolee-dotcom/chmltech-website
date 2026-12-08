"""Assurance gate for a machine-readable process design package (Chmltech Online Journal, Vol. 106, Issue 35). V1.

Fifteen deterministic checks, G1-G15, read a package in the format written by refpackage_V1.py and report findings.
None of them uses a language model; each one is a rule an engineer would apply by hand, written as code so it runs on
every revision. The checks cover topology, physical sanity, mass, element and energy balances, an independent property
check, pressure profile, separator phase feasibility, splitter consistency, the design basis, equipment, design
conditions, instrumentation structure, relief coverage and the line list. They do NOT judge relief scenarios, control
philosophy or whether a design is a good one: those stay with the engineer.

Usage:  python gate_V1.py package.json [--brief-t-d 200]     (exit status 1 if any check fails)
Python 3 standard library only.
"""
import json, math, re, sys

COMP = ["H2", "N2", "NH3", "Ar", "CH4"]
MW = {"H2": 2.016, "N2": 28.014, "NH3": 17.031, "Ar": 39.948, "CH4": 16.043}
ATOMS = {"H2": {"H": 2}, "N2": {"N": 2}, "NH3": {"N": 1, "H": 3}, "Ar": {"Ar": 1}, "CH4": {"C": 1, "H": 4}}
# The gate's OWN reference properties, kept apart from the package's basis so a wrong datum shared by the whole
# package can still be caught (G6). Heats of formation: NIST Chemistry WebBook; ammonia Antoine constants: NIST WebBook.
# NOTE (Dec 8 2026): in V1 these values are numerically identical to the reference package's own basis, and the heat
# capacities are the author's rounded values, not NIST values. G6 therefore detects departures from the author's basis,
# not errors in it, and compares values, not the temperature range they apply over. Replace REF with values from a
# property package independent of the package author before relying on G6.
REF = {"dHf_kJ_per_mol": {"H2": 0.0, "N2": 0.0, "NH3": -45.90, "Ar": 0.0, "CH4": -74.87},
       "cp_kJ_per_kmolK": {"H2": 29.2, "N2": 30.4, "NH3": 43.0, "Ar": 20.8, "CH4": 48.0},
       "dHvap_NH3_kJ_per_mol": 23.35, "antoine_NH3": {"A": 4.86886, "B": 1113.928, "C": -10.409}}
PRESSURE_RAISERS = {"compressor", "pump"}
RELIEF_NEEDED = {"vessel", "reactor", "exchanger", "compressor"}
ISA_TAG = re.compile(r"^[A-Z]{2,4}-\d{3}$")


def psat(T_C, a): return 10 ** (a["A"] - a["B"] / (T_C + 273.15 + a["C"]))


def H(s, p):
    tot = 0.0
    for ph in ("vap", "liq"):
        for c, n in s.get(ph, {}).items():
            h = p["dHf_kJ_per_mol"][c] * 1000 + p["cp_kJ_per_kmolK"][c] * (s["T_C"] + 273.15 - 298.15)
            if ph == "liq" and c == "NH3": h -= p["dHvap_NH3_kJ_per_mol"] * 1000
            tot += n * h
    return tot / 3600.0


def flows(s): return {c: s.get("vap", {}).get(c, 0.0) + s.get("liq", {}).get(c, 0.0) for c in set(s.get("vap", {})) | set(s.get("liq", {}))}
def mass(s): return sum(n * MW[c] for c, n in flows(s).items())
def atoms(s):
    a = {}
    for c, n in flows(s).items():
        for e, k in ATOMS[c].items(): a[e] = a.get(e, 0.0) + n * k
    return a


def run(pk, brief_t_d=None):
    """Return {check: [findings]} for every check; an empty list means the check passed."""
    F = {f"G{i}": [] for i in range(1, 16)}
    units = {u["tag"]: u["type"] for u in pk["pfd"]["units"]}
    S = pk["hmb"]["streams"]; pfd_s = {s["id"]: s for s in pk["pfd"]["streams"]}
    ins = {u: [s for s, d in pfd_s.items() if d["to"] == u] for u in units}
    outs = {u: [s for s, d in pfd_s.items() if d["from"] == u] for u in units}
    ok_streams = [s for s in pfd_s if s in S]

    # G1 topology: every stream joins known units or the battery limit; PFD and H&MB list the same streams
    for sid, d in pfd_s.items():
        for end in ("from", "to"):
            if d[end] != "BL" and d[end] not in units: F["G1"].append(f"{sid} {end} unknown unit {d[end]}")
    for sid in set(pfd_s) ^ set(S): F["G1"].append(f"stream {sid} in only one of PFD and H&MB")
    for u in units:
        if not ins[u] or not outs[u]: F["G1"].append(f"{u} lacks an inlet or an outlet")

    # G2 physical sanity
    for sid in ok_streams:
        s = S[sid]
        if not (s["T_C"] > -273.15 and math.isfinite(s["T_C"])): F["G2"].append(f"{sid} temperature {s['T_C']}")
        if not (s["P_bar"] > 0): F["G2"].append(f"{sid} pressure {s['P_bar']}")
        for ph in ("vap", "liq"):
            for c, n in s.get(ph, {}).items():
                if c not in COMP: F["G2"].append(f"{sid} unknown component {c}")
                elif n < 0 or not math.isfinite(n): F["G2"].append(f"{sid} {ph} {c} = {n}")

    def io(u):
        return [S[s] for s in ins[u] if s in S], [S[s] for s in outs[u] if s in S]

    # G3 mass closure, G4 element and component balances
    for u, typ in units.items():
        i, o = io(u)
        if not i or not o: continue
        mi, mo = sum(map(mass, i)), sum(map(mass, o))
        if abs(mi - mo) > 1e-3 * max(mi, 1): F["G3"].append(f"{u} mass in {mi:.1f} out {mo:.1f} kg/h")
        ai, ao = {}, {}
        for s in i:
            for e, n in atoms(s).items(): ai[e] = ai.get(e, 0) + n
        for s in o:
            for e, n in atoms(s).items(): ao[e] = ao.get(e, 0) + n
        for e in set(ai) | set(ao):
            if abs(ai.get(e, 0) - ao.get(e, 0)) > 1e-3 * max(ai.get(e, 0), 1): F["G4"].append(f"{u} element {e} in {ai.get(e, 0):.2f} out {ao.get(e, 0):.2f}")
        if typ != "reactor":
            ci, co = {}, {}
            for s in i:
                for c, n in flows(s).items(): ci[c] = ci.get(c, 0) + n
            for s in o:
                for c, n in flows(s).items(): co[c] = co.get(c, 0) + n
            for c in set(ci) | set(co):
                if abs(ci.get(c, 0) - co.get(c, 0)) > 1e-3 * max(ci.get(c, 0), 1): F["G4"].append(f"{u} component {c} in {ci.get(c, 0):.2f} out {co.get(c, 0):.2f}")

    # G5 energy balance per unit, using the package's own property basis
    pb = pk["property_basis"]; Q = pk["hmb"].get("duties_kW", {})
    for u in units:
        i, o = io(u)
        if not i or not o or u not in Q: continue
        try: r = sum(H(s, pb) for s in o) - sum(H(s, pb) for s in i) - Q[u]
        except KeyError as e: F["G5"].append(f"{u} property missing for {e}"); continue
        if abs(r) > max(25.0, 0.01 * abs(Q[u])): F["G5"].append(f"{u} energy residual {r:.0f} kW")

    # G6 independent property check: package basis against the gate's reference values
    for key in ("dHf_kJ_per_mol", "cp_kJ_per_kmolK"):
        for c, ref in REF[key].items():
            v = pb.get(key, {}).get(c)
            if v is None or abs(v - ref) > max(0.02 * abs(ref), 0.05): F["G6"].append(f"{key}[{c}] = {v}, reference {ref}")
    for key in ("dHvap_NH3_kJ_per_mol",):
        if abs(pb.get(key, 0) - REF[key]) > 0.02 * REF[key]: F["G6"].append(f"{key} = {pb.get(key)}, reference {REF[key]}")
    for t in (-30.0, 0.0, 30.0):
        if abs(psat(t, pb["antoine_NH3"]) / psat(t, REF["antoine_NH3"]) - 1) > 0.02: F["G6"].append(f"NH3 vapour pressure at {t} C differs from reference")

    # G7 pressure profile: only pressure raisers may raise pressure
    for u, typ in units.items():
        i, o = io(u)
        if not i or not o: continue
        pin, pout = min(s["P_bar"] for s in i), max(s["P_bar"] for s in o)
        if typ in PRESSURE_RAISERS:
            if pout <= pin: F["G7"].append(f"{u} does not raise pressure ({pin} to {pout} bar)")
        elif pout > pin + 1e-6: F["G7"].append(f"{u} raises pressure from {pin} to {pout} bar")

    # G8 phase feasibility at a vessel with vapour and liquid outlets: vapour NH3 partial pressure = saturation pressure
    for u, typ in units.items():
        if typ != "vessel": continue
        for sid in outs[u]:
            s = S.get(sid)
            if not s or sum(s["vap"].values()) <= 0: continue
            liq_out = any(sum(S[o].get("liq", {}).values()) > 0 for o in outs[u] if o in S)
            y = s["vap"].get("NH3", 0) / sum(s["vap"].values()); ps = psat(s["T_C"], REF["antoine_NH3"])
            if liq_out and abs(y * s["P_bar"] / ps - 1) > 0.05:
                F["G8"].append(f"{sid}: NH3 partial pressure {y * s['P_bar']:.2f} bar vs saturation {ps:.2f} bar at {s['T_C']} C")
            if liq_out and ps >= s["P_bar"]: F["G8"].append(f"{u}: liquid NH3 reported above its saturation temperature")

    # G9 splitter outlets share the inlet composition and temperature
    for u, typ in units.items():
        if typ != "splitter": continue
        i, o = io(u)
        if not i or not o: continue
        tot_in = sum(sum(flows(s).values()) for s in i)
        xin = {c: sum(flows(s).get(c, 0) for s in i) / tot_in for c in COMP}
        for sid in outs[u]:
            s = S.get(sid); n = sum(flows(s).values()) if s else 0
            if not n: continue
            if max(abs(flows(s).get(c, 0) / n - xin[c]) for c in COMP) > 1e-4 or abs(s["T_C"] - i[0]["T_C"]) > 0.1:
                F["G9"].append(f"{u}: outlet {sid} differs in composition or temperature from the inlet")

    # G10 design basis: the package's product rate against the engineer's brief
    brief = brief_t_d if brief_t_d is not None else pk["basis"].get("brief_product_t_d")
    prod = [S[s] for s, d in pfd_s.items() if d["to"] == "BL" and s in S and sum(S[s].get("liq", {}).values()) > 0]
    if brief is not None and prod:
        t_d = sum(s["liq"].get("NH3", 0) for s in prod) * MW["NH3"] * 24 / 1000
        if abs(t_d / brief - 1) > 0.02: F["G10"].append(f"product {t_d:.1f} t/d against brief {brief} t/d")

    # G11 equipment list matches the PFD, tags unique
    tags = [e["tag"] for e in pk["equipment_list"]]
    for t in {t for t in tags if tags.count(t) > 1}: F["G11"].append(f"duplicate equipment tag {t}")
    for t in set(units) - set(tags): F["G11"].append(f"{t} on PFD but not in equipment list")
    for t in set(tags) - set(units): F["G11"].append(f"{t} in equipment list but not on PFD")

    # G12 design conditions cover the operating envelope (10% pressure margin)
    for e in pk["equipment_list"]:
        u = e["tag"]
        if u not in units: continue
        conn = [S[s] for s in ins[u] + outs[u] if s in S]
        if not conn: continue
        maxP, maxT = max(s["P_bar"] for s in conn), max(s["T_C"] for s in conn)
        if e["design_P_bar"] < 1.1 * maxP - 1e-6: F["G12"].append(f"{u} design {e['design_P_bar']} bar < 1.1 x {maxP} bar")
        if e["design_T_C"] < maxT: F["G12"].append(f"{u} design {e['design_T_C']} C < operating {maxT:.0f} C")

    # G13 instrumentation: tag format and uniqueness, complete loops, locations exist, level valve on a liquid outlet
    itags = [x["tag"] for x in pk["instruments"]]
    for t in {t for t in itags if itags.count(t) > 1}: F["G13"].append(f"duplicate instrument tag {t}")
    loops = {}
    for x in pk["instruments"]:
        if not ISA_TAG.match(x["tag"]): F["G13"].append(f"tag {x['tag']} not in ISA-style form")
        if x["on"] not in units and x["on"] not in pfd_s: F["G13"].append(f"{x['tag']} located on unknown item {x['on']}")
        loops.setdefault(x["loop"], []).append(x)
    for lp, xs in loops.items():
        roles = sorted(x["role"] for x in xs)
        if roles != ["controller", "final", "sensor"]: F["G13"].append(f"loop {lp} has roles {roles}")
        letters = {x["tag"][0] for x in xs}
        if len(letters) > 1: F["G13"].append(f"loop {lp} mixes variables {sorted(letters)}")
        sen = [x for x in xs if x["role"] == "sensor"]; fin = [x for x in xs if x["role"] == "final"]
        if sen and fin and sen[0]["tag"].startswith("L"):
            v, f = sen[0]["on"], fin[0]["on"]
            if not (f in pfd_s and pfd_s[f]["from"] == v and f in S and sum(S[f].get("liq", {}).values()) > 0):
                F["G13"].append(f"level loop {lp}: final element on {f} is not a liquid outlet of {v}")

    # G14 relief coverage and set pressures
    rel = pk.get("relief_devices", [])
    dP = {e["tag"]: e["design_P_bar"] for e in pk["equipment_list"]}
    for u, typ in units.items():
        if typ in RELIEF_NEEDED and not any(r["protects"] == u for r in rel): F["G14"].append(f"{u} has no relief device")
    for r in rel:
        if r["protects"] not in units: F["G14"].append(f"{r['tag']} protects unknown item {r['protects']}")
        elif r["protects"] in dP and r["set_P_bar"] > dP[r["protects"]] + 1e-6: F["G14"].append(f"{r['tag']} set {r['set_P_bar']} bar above design {dP[r['protects']]} bar")

    # G15 line list: every line names a real stream, every stream has a line
    lines = pk.get("line_list", [])
    for l in lines:
        if l["stream"] not in pfd_s: F["G15"].append(f"{l['line']} refers to unknown stream {l['stream']}")
    for sid in set(pfd_s) - {l["stream"] for l in lines}: F["G15"].append(f"stream {sid} has no line number")
    return F


NAMES = {"G1": "Topology and stream list", "G2": "Physical sanity", "G3": "Mass closure per unit", "G4": "Element and component balance",
         "G5": "Energy balance per unit", "G6": "Independent property check", "G7": "Pressure profile", "G8": "Separator phase feasibility",
         "G9": "Splitter consistency", "G10": "Design basis against brief", "G11": "Equipment list against PFD",
         "G12": "Design conditions cover operation", "G13": "Instrument tags and loops", "G14": "Relief coverage and set pressure",
         "G15": "Line list against streams"}

if __name__ == "__main__":
    pk = json.load(open(sys.argv[1]))
    brief = float(sys.argv[sys.argv.index("--brief-t-d") + 1]) if "--brief-t-d" in sys.argv else None
    res = run(pk, brief)
    for g, fs in res.items():
        print(f"{g:4s} {NAMES[g]:36s} {'PASS' if not fs else 'FAIL'}")
        for f in fs: print("       -", f)
    sys.exit(1 if any(res.values()) else 0)
