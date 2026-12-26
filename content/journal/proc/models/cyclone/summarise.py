"""Collect the solved cases, hand methods and measurements into results.json. Usage: python3 summarise.py <k-eps case> <t0> <Reynolds-stress case> <t0> <LES case> <t0> [others ...]"""
import json, os, re, sys
import numpy as np
import hand as H, post, foamio as F, mesh as M
HERE = os.path.dirname(os.path.abspath(__file__)); U = 16.1; q = .6 * U * U; C = {}; a = sys.argv[1:]; pairs = list(zip(a[::2], map(float, a[1::2])))
for n, t0 in pairs:
    o = post.run(n, t0); c = f"{HERE}/cases/{n}"; m = F.Mesh(c); T = post.times(c); i = m.patch("inlet"); A = np.abs(m.Sf[i][:, 0]); hd = []; tap = post.taps(m)
    for t in T: p = F.read_field(c, t, "p", m)[0]; hd.append(float(1.2 * ((p[m.owner[i]] * A).sum() / A.sum() - tap(p))))
    o["dp_t"] = dict(t=[float(t) for t in T], dp=hd); X = m.C; r = np.hypot(X[:, 0], X[:, 1]); u = 0
    for t in o["times"]: u = u + F.read_field(c, t, "U", m)[0] / len(o["times"])
    ut = (u[:, 0] * X[:, 1] - u[:, 1] * X[:, 0]) / np.maximum(r, 1e-9) / U; kr = np.round(r / .29 / .012).astype(int); kz = np.round(X[:, 2] / .29 / .03).astype(int); key = kr * 10000 + kz + 500; _, inv = np.unique(key, return_inverse=True); s = lambda v: np.bincount(inv, v * m.V) / np.bincount(inv, m.V)
    np.savez_compressed(f"{c}/rz.npz", r=s(r), z=s(X[:, 2]), ut=s(ut), uz=s(u[:, 2] / U), ur=s((u[:, 0] * X[:, 0] + u[:, 1] * X[:, 1]) / np.maximum(r, 1e-9) / U))
    o["v_core"] = float(np.mean([np.interp(.5, v["r"], v["ut"]) for v in o["planes"].values()])); o["d50"] = H.cut_from_swirl(o["v_core"], U); o["cells"] = m.ncells; C[n] = o; k = [v for v in o["planes"].values()]; print(n, "dp", round(o["dp"]), "to outlet", round(o["dp_out"]), "v_core", round(o["v_core"], 2), "d50", round(o["d50"] * 1e6, 2), "half-window dp", [round(float(np.mean(x))) for x in np.array_split(o["dp_hist"], 2)], "ut_max", [round(v["ut_max"], 2) for v in k], "rms t/a", [(round(v["rms_t"], 2), round(v["rms_a"], 2)) for v in k])
L = json.load(open(f"{HERE}/lda.json")); vc = float(np.mean([.5 * (abs(np.interp(-.5, *np.array(v).T)) + np.interp(.5, *np.array(v).T)) for k, v in L.items() if k[0] == "t"])); mx = {k: float(np.mean([max(abs(np.array(v)[np.array(v)[:, 0] < 0][:, 1])), max(np.array(v)[np.array(v)[:, 0] > 0][:, 1])])) for k, v in L.items() if k[0] == "t"}
json.dump(dict(ke=pairs[0][0], rsm=pairs[1][0], les=pairs[2][0], dp_exp=773.1, ut_exp=mx, v_core_exp=vc, d50_lda=H.cut_from_swirl(vc, U), d50_exp=[H.d_of(s, U) for s in (1.1e-3, 1.5e-3)], hand=dict(q=q, Eu=H.euler(), d50=H.cut(U), swirl=H.barth(U), stk={k: H.stk(v, U) for k, v in H.cut(U).items()}), cases=C), open(f"{HERE}/results.json", "w"), indent=0); print(mx)
