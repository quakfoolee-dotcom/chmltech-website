"""Collect every packed bed result into results.json. Usage: python3 summarise.py"""
import glob, json, math, os
import numpy as np
import fluids.packed_bed as pb
import bed as B
H = os.path.dirname(os.path.abspath(__file__)); C = {}
for f in glob.glob(H + "/cases/*/post.json"):
    o = json.load(open(f)); a, b, g = B.ergun(o["U0"], o["dp"], o["eps"], o["rho"], o["visc"])
    o["M"] = o["q_jet"] * o["lam_theory"] / g; o["ratio_total"] = o["q_jet"] / (g * o["L"]); o["Re_p"] = o["rho"] * o["U0"] * o["dp"] / o["visc"]; o["Re_noz"] = o["rho"] * o["Un"] * o["dn"] / o["visc"]; C[o["name"]] = o
base = C["base"]
open_ = [o for n, o in C.items() if not o["baffle"] and o["hs"] == B.HS and o["L"] == B.L and o["lev"] == 1.0 and n not in ("darcy", "prof7")]
x = np.log([o["M"] for o in open_]); y = np.log([o["cov"][0] for o in open_]); n_, lnA = np.polyfit(x, y, 1); fit = np.exp(lnA + n_ * x)
R = dict(fit=dict(A=float(math.exp(lnA)), n=float(n_), worst=float(np.abs(fit / np.exp(y) - 1).max()), cases=len(open_), Mmin=float(min(np.exp(x))), Mmax=float(max(np.exp(x)))))
R["M_for"] = {str(c): (c / R["fit"]["A"]) ** (1 / R["fit"]["n"]) for c in (.05, .1, .2)}
p1 = lambda n: float(math.exp(lnA) * C[n]["M"] ** n_ / C[n]["cov"][0] - 1)
R["off"] = {n: p1(n) for n in C if not C[n]["baffle"] and C[n]["lev"] == 1.0 and n != "prof7"}       # fit ÷ solved − 1, every case, including those left out of the fit
ge = lambda U: pb.dP_packed_bed(B.DP, B.EPS, U, B.RHO, B.MU, L=1, Method="Erdim, Akgiray & Demir"); nl = math.log(ge(B.U0 * 1.01) / ge(B.U0 / 1.01)) / (2 * math.log(1.01)); lamE = B.J11 / B.R * math.sqrt(nl)
R["erdim_base"] = dict(n_local=nl, M=base["q_jet"] * lamE / ge(B.U0)); R["erdim_base"]["cov"] = R["fit"]["A"] * R["erdim_base"]["M"] ** n_; R["Rem"] = {k: B.RHO * .3 * d / B.MU / (1 - B.EPS) for k, d in (("dp3", 3e-3), ("dp12", 12e-3))}
R["mesh"] = {k: C[n]["cov"][0] for k, n in (("c", "base_c"), ("m", "base"), ("f", "base_f"))}
vals = {}
for U, dp in ((.1, 3e-3), (.3, 3e-3), (.6, 3e-3), (.3, 1e-3), (.3, 6e-3), (.3, 12e-3)):
    e = B.ergun(U, dp)[2]; r = {m: pb.dP_packed_bed(dp, B.EPS, U, B.RHO, B.MU, L=1, Method=m) / e - 1 for m in ("Erdim, Akgiray & Demir", "Carman", "KTA", "Brauer")}
    vals[f"{U}_{dp}"] = dict(U=U, dp=dp, Re=B.RHO * U * dp / B.MU, ergun=e, **r)
R["corr"] = vals
e = lambda ep: B.ergun(B.U0, B.DP, ep)[2]; R["eps_sens"] = dict(m01=e(.37) / e(.38) - 1, p01=e(.39) / e(.38) - 1, m02=e(.36) / e(.38) - 1, p02=e(.40) / e(.38) - 1)
def Uof(g, ep): a, b, _ = B.ergun(1, B.DP, ep); return (-a + math.sqrt(a * a + 4 * b * g)) / 2 / b
R["loose"] = Uof(B.ergun(B.U0)[2], .40) / B.U0 - 1
L = json.load(open(H + "/lbm.json")); ZH = {"1": 42.14, "2": 162.9, "4": 435.0}; S = {}
for t in "124":
    st = {k.split("_")[2]: v for k, v in L.items() if k.startswith(f"st_{t}_")}; phi = st["48"]["phi"]; eps = 1 - phi; erg = 150 * phi ** 2 / eps ** 3
    kf = 18 * phi * ZH[t]; sw = []
    for k, v in L.items():
        if k.startswith(f"re_{t}_"): Re = v["Re"]; sw.append((Re, v["fv"], (150 * phi ** 2 + 1.75 * phi * Re) / eps ** 3))
    S[t] = dict(eps=eps, zh=ZH[t], K={n: v["K"] for n, v in st.items()}, ergun_visc=erg, exact_visc=kf, ergun_vs_exact=erg / kf - 1, sweep=sorted(sw))
R["lbm"] = S
keep = ("name", "dn", "dp", "L", "hs", "U0", "baffle", "lev", "cells", "Un", "q_jet", "ergun", "M", "ratio_total", "Re_p", "Re_noz", "dpdz_deep", "lam_theory", "lam_cfd", "z1", "lead", "cov_prev", "res", "skipped", "cpu", "iters")
R["cases"] = {n: dict({k: o[k] for k in keep}, cov0=o["cov"][0], umax0=o["umax"][0], umin0=o["umin"][0]) for n, o in sorted(C.items())}
R["base"] = dict(D=B.D, L=B.L, dp=B.DP, eps=B.EPS, U0=B.U0, rho=B.RHO, mu=B.MU, hs=B.HS, dP=B.ergun(B.U0)[2] * B.L, Q=B.U0 * math.pi / 4 * B.D ** 2 * 3600)
json.dump(R, open(H + "/results.json", "w"), indent=1)
if __name__ == "__main__": print(json.dumps({k: R[k] for k in ("fit", "M_for", "mesh", "corr", "eps_sens", "loose", "base")}, indent=1)); print({t: (round(v["ergun_vs_exact"], 3), v["K"], [(round(a), round(b), round(c)) for a, b, c in v["sweep"]]) for t, v in S.items()})
