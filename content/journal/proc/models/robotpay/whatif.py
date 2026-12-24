"""Run after model.py: lease prices for a better humanoid, and the 6,000-hour job under other assumptions. Adds "fee_what_if" and "robust" to results.json."""
import json, os, numpy as np, model as M
n = 40000; v = M.draw(np.random.default_rng(5).random((n, len(M.K)))); c = lambda x: np.full(n, float(x)); out = {}
for lab, ch in {"pace and running": dict(h_pace=c(1), h_up=c(.9)), "and 5% help": dict(h_pace=c(1), h_up=c(.9), h_help=c(.05))}.items():
    for J, s in ((4000, 2), (6000, 3)): out[f"{lab} {J}"] = M.even(lambda f: np.median(M.npv(dict(v, **ch), J, s, fee=f)["humanoid"][0]), 0)
T = {}
for lab, ch, kw in (("As in Table 2", {}, {}), ("Five years instead of seven", {}, dict(years=5)), ("Discount rate 15%", {}, dict(rate=.15)), ("Labor cost 30% higher", dict(wage=v["wage"] * 1.3), {}), ("Nothing kept from either purchase", dict(m_keep=c(0), f_keep=c(0)), {}),
    ("Arm cell keeps as much as the mobile robot", dict(f_keep=v["m_keep"]), {}), ("Totes carried one at a time (81% walking)", dict(walk=c(.81)), {}), ("Mobile robot does no lifting", dict(m_lift=c(0)), {}), ("Mobile robot at half a person's pace", dict(m_pace=c(.5)), {}),
    ("Humanoid at a person's pace", dict(h_pace=c(1)), {}), ("Humanoid helped 4% of the time", dict(h_help=c(.04)), {}), ("Everything best for the humanoid", dict(h_pace=c(1), h_up=c(.92), h_help=c(.04), h_fee=c(6500), h_site=c(10e3), h_dep=c(20e3)), {})):
    o = M.npv(dict(v, **ch), 6000, 3, **kw); T[lab] = {k: [float(np.median(x[0])), float((x[0] > 0).mean())] for k, x in o.items()}; T[lab]["fixed_beats_mobile"] = float((o["fixed"][0] > o["mobile"][0]).mean())
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json"); R = json.load(open(p)); R["fee_what_if"] = out; R["robust"] = T; json.dump(R, open(p, "w"), indent=1); print(out)
for k, x in T.items(): print(f"{k:45s}", {a: (round(b[0] / 1e3), round(b[1], 3)) if isinstance(b, list) else round(b, 2) for a, b in x.items()})
