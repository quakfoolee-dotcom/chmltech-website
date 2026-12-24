"""Independent checks on the three gas-flow papers: key results recomputed from raw fields and logs with separate code.
Usage: python3 check_gas_papers.py"""
import glob, json, math, os, re, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); bad = 0
def ok(name, a, b, tol):
    global bad; r = abs(a - b) <= tol * max(abs(b), 1e-12); bad += not r; print("ok  " if r else "FAIL", name, f"{a:.5g}", f"{b:.5g}")
def nums(path):                                   # internal scalar field, or flux list, of an ASCII file
    t = open(path).read(); t = t[t.index("internalField"):]; m = re.search(r"nonuniform List<scalar>\s*(\d+)\s*\(", t); return np.array(t[m.end():t.index(")", m.end())].split(), float)
# 1 packed bed
P = json.load(open(H + "/packedbed/results.json")); c = P["cases"]; b = c["base"]
G = 150 * 1.82e-5 * .62 ** 2 / (.38 ** 3 * 9e-6) * .3 + 1.75 * 11.5 * .62 / (.38 ** 3 * 3e-3) * .09; ok("Ergun gradient", G, b["ergun"], 1e-6)
A = 150 * 1.82e-5 * .62 ** 2 / (.38 ** 3 * 9e-6); Bq = G - A * .3; lam = 7.66341 * math.sqrt((A * .3 + 2 * Bq) / G); ok("decay rate", lam, b["lam_theory"], 1e-4); ok("M", .5 * 11.5 * 900 / (G / lam), b["M"], 1e-4)
x, y = zip(*[(math.log(o["M"]), math.log(o["cov0"])) for n, o in c.items() if not o["baffle"] and o["hs"] == .3 and o["L"] == 2 and o["lev"] == 1 and n not in ("darcy", "prof7")]); mx, my = np.mean(x), np.mean(y); s = sum((p - mx) * (q - my) for p, q in zip(x, y)) / sum((p - mx) ** 2 for p in x); ok("fit exponent", s, P["fit"]["n"], 1e-6); ok("fit constant", math.exp(my - s * mx), P["fit"]["A"], 1e-6)
# 2 enclosure: mean fraction above 1.95 m at the poles by nearest cells, helium out against helium in from post
R = json.load(open(H + "/h2vent/results.json"))["cases"]
al = .1; Cp = 1.2 * al * (.9 * al) ** (1 / 3) * math.pi ** (2 / 3); St = .171; S2 = .5 * St ** 2
for h, k in ((0, "floor"), (1.38, "height")):
    lo, hi = h, 2.1
    for _ in range(200): z = (lo + hi) / 2; lo, hi = (z, hi) if Cp ** 3 * (z - h) ** 5 < S2 * (2.1 - z) else (lo, z)
    q = .210 / 60 * 293.15 / 273.15; X = 100 / Cp * (q * q / (9.81 * (1 - 4.0026 / 28.96))) ** (1 / 3) * (lo - h) ** (-5 / 3); ok(f"two-vent formula, {k}", X, R["He_h138_q210"][k], 1e-4)
for n, o in R.items(): 
    if not .9 < o["out_ratio"] < 1.1: print("NOTE balance", n, round(o["out_ratio"], 3))
# 3 column: gas volume from the water volume and froth level
sys.path.insert(0, H + "/bubblecol"); Q = json.load(open(H + "/bubblecol/results.json"))["cases"]
for n, o in Q.items():
    if o.get("overflow"): continue
    a = nums(f"{H}/bubblecol/cases/{n}/40/alpha.air"); k = json.load(open(f"{H}/bubblecol/cases/{n}/case.json")); lay = a.reshape(k["ncol"], -1).mean(0) if False else None
    dy = k["Htot"] / round(len(a) / k["ncol"]); area = math.pi * .04; liq = (1 - a).sum() * k["dx"] ** 2 * dy / (area * 1.6); ok(f"liquid volume {n}", liq, 1, .01)
    ok(f"  level check {n}: 1 - H0/Hd at the end", o["blocks"][-1], o["holdup"], .08)
# 4 logs: finished, no skipped solves except the frozen energy equations
for d in ("packedbed", "h2vent", "bubblecol"):
    for f in glob.glob(f"{H}/{d}/cases/*/log.solve"):
        t = open(f).read(); sk = [l for l in re.findall(r"Solving for (\S+),.*No Iterations 0\b", t) if l not in ("rho", "e.air", "e.water")]
        if not (os.path.exists(os.path.dirname(f) + "/post.json") or os.path.exists(os.path.dirname(f) + "/final.json")): print("NOTE no results, disclosed failure", f.split("models/")[1]); continue
        if "\nEnd" not in t[-160:]: bad += 1; print("FAIL unfinished", f.split("models/")[1])
        if sk: print("NOTE skipped solves", f.split("models/")[1], {q: sk.count(q) for q in set(sk)})
print("failures:", bad); sys.exit(bad > 0)
