"""Fixed robot, mobile robot or leased humanoid for one tote-moving job: payback and net present value under uncertainty.
Chmltech Online Journal, Vol. 106, Issue 62. Money in Canadian dollars of 2026, before tax. Run: python3 model.py  (writes results.json, about two minutes)
V2 (Dec 23 2026), after review: both purchases keep a resale value that falls with age; conveyor share follows from walking and lifting; mobile robot's pace and running time are inputs;
  the humanoid starts as one robot and goes back after a year if it loses money; worth of information without the upward bias of small inner samples; worth of price quotes added.
V1 (Dec 23 2026): first version."""
import json, os, numpy as np
FX, DAYS, YEARS, RATE = 1.44, 250, 7, .10
# name: (low, most likely, high), triangular; source or reason in the paper's Table 1
P = {
 "wage": (26., 31., 42.),            # loaded labor cost, $/h
 "walk": (.45, .58, .70),            # share of the job's hours that is walking; the rest is lifting on and off
 "stop": (.02, .10, .25),            # chance a year that the job moves or ends
 # fixed: 60 m of conveyor and one programmed arm at the end
 "conv": (60., 150., 400.),          # US$ per foot installed
 "arm": (130e3, 175e3, 260e3),       # arm cell, installed
 "f_walk": (.90, .96, 1.0), "f_lift": (.35, .50, .60),    # share of the walking and of the lifting taken over
 "f_help": (.02, .05, .12), "f_run": (8e3, 13e3, 22e3), "f_keep": (.20, .40, .60),    # helper time, yearly running cost, share of the arm cell's price that can be used elsewhere when new
 # mobile robot with a top module
 "m_inv": (70e3, 130e3, 215e3), "m_walk": (.80, .92, .98), "m_lift": (.0, .25, .60), "m_pace": (.50, .80, 1.0), "m_up": (.70, .85, .95),
 "m_help": (.02, .05, .15), "m_run": (6e3, 12e3, 22e3), "m_keep": (.50, .70, .90),
 # leased humanoid
 "h_fee": (6500., 8500., 10000.),    # US$ a month
 "h_dep": (20e3, 25e3, 45e3),        # US$, one time, each robot
 "h_pace": (.35, .60, .95),          # output per running hour against a person
 "h_up": (.55, .75, .92),            # share of the scheduled hours it is running
 "h_help": (.04, .12, .35),          # helper time for each hour of the job it does
 "h_site": (10e3, 30e3, 70e3),       # fence or zone, network, risk assessment
}
K = list(P)
def tri(u, a, c, b): f = (c - a) / (b - a); return np.where(u < f, a + np.sqrt(u * (b - a) * (c - a)), b - np.sqrt((1 - u) * (b - a) * (b - c)))
def draw(U): return {k: tri(U[:, i], *P[k]) for i, k in enumerate(K)}
def npv(v, hours, shifts, fee=None, years=YEARS, rate=RATE):
    """hours: person-hours the job takes in a year. Returns NPV, first cost and yearly benefit for each machine."""
    w = v["wage"]; J = hours; r = 1 / (1 + rate); q = (1 - v["stop"]) * r; S = shifts * 8 * DAYS; ann = q * (1 - q ** years) / (1 - q)     # present value of 1 a year while the job lasts; nothing in the year it ends
    left = sum((1 - v["stop"]) ** (t - 1) * v["stop"] * r ** t * (1 - t / years) for t in range(1, years + 1))                             # job ends in year t: what is left of a value that falls evenly to nothing by the horizon
    out = {}
    I = v["conv"] * 60 / .3048 * FX + v["arm"]; b = J * (v["walk"] * v["f_walk"] + (1 - v["walk"]) * v["f_lift"]) * (1 - v["f_help"]) * w - v["f_run"]
    out["fixed"] = (-I + b * ann + left * v["arm"] * v["f_keep"], I, b)
    n = np.maximum(1, np.ceil(J * v["walk"] * v["m_walk"] / (v["m_up"] * v["m_pace"] * S) - .05)); I = v["m_inv"] * (1 + .55 * (n - 1))   # another unit once the last is more than 5% short
    b = J * (v["walk"] * v["m_walk"] + (1 - v["walk"]) * v["m_lift"]) * (1 - v["m_help"]) * w - v["m_run"] * n; out["mobile"] = (-I + b * ann + left * I * v["m_keep"], I, b)
    cap = S * v["h_up"] * v["h_pace"]; f = (v["h_fee"] if fee is None else fee) * 12 * FX; net = (1 - v["h_help"]) * w; dep = v["h_dep"] * FX
    one = np.minimum(J, cap) * net - f; lo = np.maximum(1, np.floor(J / cap)); rest = ann - q; best = np.full(np.shape(w), -np.inf)        # one robot for a year; then none, or as many as earn most
    for m in (np.ones_like(w), lo, lo + 1): best = np.maximum(best, (np.minimum(J, m * cap) * net - m * f) * rest - (m - 1) * dep * (1 - v["stop"]) * r)
    I = dep + v["h_site"]; out["humanoid"] = (-I + one * q + np.maximum(best, 0), I, one)
    return out
def payback(I, b): return np.where(b > 0, I / np.where(b > 0, b, 1), np.inf)
def saltelli(f, n, d, rng):                                                    # first-order and total Sobol indices (Saltelli 2010; Jansen 1999)
    A, B = rng.random((n, d)), rng.random((n, d)); fa, fb = f(A), f(B); V = np.var(np.r_[fa, fb]); S, T = [], []
    for i in range(d): C = A.copy(); C[:, i] = B[:, i]; fc = f(C); S.append(np.mean(fb * (fc - fa)) / V); T.append(.5 * np.mean((fa - fc) ** 2) / V)
    return np.array(S), np.array(T)
def evppi(keys, J, s, fee=None, no=500, ni=8000):
    """Worth of knowing the inputs in keys before choosing. The same inner draws serve every answer, so noise in the averages does not pass for value."""
    g = np.random.default_rng(3); base = g.random((ni, len(K))); A = []
    for _ in range(no):
        u = base.copy()
        for q in keys: u[:, K.index(q)] = g.random()
        z = npv(draw(u), J, s, fee); A.append([z[k][0].mean() for k in z] + [0])
    A = np.array(A); return float(A.max(1).mean() - A.mean(0).max())
CASES = {"1 shift, 1,250 h": (1250, 1), "2 shifts, 2,500 h": (2500, 2), "2 shifts, 4,000 h": (4000, 2), "3 shifts, 6,000 h": (6000, 3), "3 shifts, 12,000 h": (12000, 3)}
ASK = {"stop": ("stop",), "split": ("walk", "m_lift", "f_lift"), "quotes": ("conv", "arm", "m_inv"), "mobile": ("m_pace", "m_up", "m_help"), "robot": ("h_pace", "h_up", "h_help")}
def shifts(h): return 1 if h <= 1750 else 2 if h <= 4500 else 3
def even(f, target):                                                           # highest lease at which f(fee) still beats the target, to US$25
    lo, hi = 0., 20000.
    if f(lo) <= target: return 0.
    while hi - lo > 25: m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) > target else (lo, m)
    return lo
def main():
    rng = np.random.default_rng(58); N = 200000; v = draw(rng.random((N, len(K)))); R = {"K": K, "P": P, "N": N}
    for name, (J, s) in CASES.items():
        o = npv(v, J, s); X = np.stack([o[k][0] for k in o]); win = np.argmax(np.vstack([np.zeros(N), X]), 0); c = {}
        for i, k in enumerate(o):
            n, I, b = o[k]; pb = payback(I, b); c[k] = dict(npv=np.percentile(n, [5, 10, 25, 50, 75, 90, 95]).tolist(), mean=float(n.mean()), pos=float((n > 0).mean()), I=np.percentile(I, [10, 50, 90]).tolist(), b=np.percentile(b, [10, 50, 90]).tolist(),
                pb=[float(x) if np.isfinite(x) else None for x in np.percentile(pb, [10, 50, 90], method="lower")], never=float((b <= 0).mean()), best=float((win == i + 1).mean()))
        c["none"] = float((win == 0).mean()); R.setdefault("cases", {})[name] = c
    w = {q: x[:40000] for q, x in v.items()}
    J, s = CASES["3 shifts, 6,000 h"]; R["sobol"] = {}
    for k in ("fixed", "mobile", "humanoid"): S, T = saltelli(lambda U: npv(draw(U), J, s)[k][0], 40000, len(K), np.random.default_rng(1)); R["sobol"][k] = dict(S=S.tolist(), T=T.tolist())
    R["evppi"] = {n: {a: evppi(q, *CASES[n]) for a, q in ASK.items()} for n in list(CASES)[1:]}
    # lease at which the median draw breaks even, and at which the humanoid's mean value equals the best other choice
    R["fee_even"], R["fee_match"] = {}, {}; R["zero"] = {}
    for n, (J, s) in CASES.items():
        o = npv(w, J, s); alt = max(0, o["fixed"][0].mean(), o["mobile"][0].mean()); R["fee_even"][n] = even(lambda f: np.median(npv(w, J, s, fee=f)["humanoid"][0]), 0); R["fee_match"][n] = even(lambda f: npv(w, J, s, fee=f)["humanoid"][0].mean(), alt)
    h = np.arange(1000, 6001, 50)
    for k in ("fixed", "mobile"): R["zero"][k] = int(next(x for x in h if np.median(npv(w, x, shifts(x))[k][0]) > 0))
    hh, qq = np.arange(1000, 9001, 250), np.arange(0, .401, .02); M = []      # where each machine has the highest expected value
    for q in qq:
        z = dict(w, stop=np.full(40000, max(q, 1e-6))); M.append([[0] + [float(np.mean(x[0])) for x in npv(z, h, shifts(h)).values()] for h in hh])
    R["map"] = dict(h=hh.tolist(), q=qq.tolist(), m=M)
    # the maker's own illustration: 120 h a week, a person's pace, always running, no help, US$30.50 an hour
    def yearly(wage=30.5 * FX, up=1., pace=1., help=0., h=6240): return h * up * pace * (1 - help) * wage - 8500 * 12 * FX
    ch = [("Vancouver labor cost, $31 an hour", dict(wage=31.)), ("Running 75% of scheduled hours", dict(up=.75)), ("At 60% of a person's pace", dict(pace=.6)), ("Helped 12% of the time", dict(help=.12)), ("On two eight-hour shifts, five days", dict(h=4000))]
    z = {}; R["maker"] = [("The maker's illustration", yearly(), yearly())]
    for lab, c in ch: z.update(c); R["maker"].append((lab, yearly(**z), yearly(**c)))
    json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json"), "w"), indent=1); return R
if __name__ == "__main__":
    R = main()
    for n, c in R["cases"].items():
        print(n, "none best", round(c["none"], 3))
        for k in ("fixed", "mobile", "humanoid"): x = c[k]; print(f"   {k:9s} NPV p10/50/90 {x['npv'][1]/1e3:7.0f} {x['npv'][3]/1e3:7.0f} {x['npv'][5]/1e3:7.0f} mean {x['mean']/1e3:.0f} pos {x['pos']:.4f} best {x['best']:.3f}  I50 {x['I'][1]/1e3:.0f} b50 {x['b'][1]/1e3:.0f} pb {x['pb'][1]} never {x['never']:.3f}")
    print("even", R["fee_even"], "\nmatch", R["fee_match"], "\nzero", R["zero"], "\nmaker", R["maker"])
    for n, e in R["evppi"].items(): print(n, {k: round(x) for k, x in e.items()})
    for k, s in R["sobol"].items(): print(k, sorted([(round(t, 2), n) for t, n in zip(s["T"], K)], reverse=True)[:7])
    m = np.array(R["map"]["m"]); print("map (0 none, 1 fixed, 2 mobile, 3 humanoid)")
    for q, r in list(zip(R["map"]["q"], m.argmax(2)))[::-1]: print(f"{q:.2f}", "".join(map(str, r)))
