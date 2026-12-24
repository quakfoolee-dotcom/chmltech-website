"""Issue 61 experiment. Start python3 run.py once for each processor core.  Results in out/*.npz and out/*.json; about 1.5 hours on two cores.
Arms: clean (one tidy scene), looks (lighting, greys, shadows varied), mech (looks + friction, size, force, camera error), informed (mech + tray marks and neighbours). Three networks per arm."""
import sys, os, json, time, pickle, numpy as np
from policy import *
ARMS = dict(clean=clean, looks=looks, mech=looks_mech, informed=informed); SEEDS = range(3); NP, NG = 6000, 4; O = "out"; os.makedirs(O, exist_ok=True)
CONDS = [("Same as training", None)] + [(k, i) for k in SHIFTS for i in range(len(SHIFTS[k]))] + [("Site", None)]
maker = lambda k, i: clean if k == "Same as training" else site if k == "Site" else shifted(k, i)
def data(arm):
    f = f"{O}/data_{arm}.npz"
    if os.path.exists(f): return
    c = Cell(); r = np.random.default_rng([57, list(ARMS).index(arm)]); im = np.empty((NP, PX, PX), np.float32); k, g, y = [], [], []; t = time.time()
    for n in range(NP):
        s = ARMS[arm](r); im[n] = norm(c.picture(s, r))
        for q in grasps(r, s, NG): k.append(n); g.append(q); y.append(c.grasp(s, *q))
    np.savez(f, im=im.astype(np.float16), k=k, g=np.array(g, np.float32), y=np.array(y)); print("data", arm, np.mean(y).round(3), round(time.time() - t), flush=True)
def load(arm): z = np.load(f"{O}/data_{arm}.npz"); return dict(im=z["im"].astype(np.float32), k=z["k"], g=z["g"], y=z["y"])
def train(arm, seed):
    f = f"{O}/net_{arm}_{seed}.pkl"
    if os.path.exists(f): return
    t = time.time(); D = load(arm); p = fit(init(jax.random.key(seed)), D, np.random.default_rng([seed, 1]), 2600); pickle.dump(jax.device_get(p), open(f, "wb")); print("net", arm, seed, round(time.time() - t), flush=True)
get = lambda arm, seed: pickle.load(open(f"{O}/net_{arm}_{seed}.pkl", "rb"))
def trials(c, r, mk, n, nets, extra=True):                                 # the same scenes and pictures for every policy; returns held (0/1) and confidence
    H = {k: [] for k in list(nets) + (["rule", "perfect"] if extra else [])}; Q = {k: [] for k in nets}
    for _ in range(n):
        s = mk(r); im = c.picture(s, r)
        for k, p in nets.items(): x, y, a, q = choose(p, im); H[k].append(int(c.grasp(s, x, y, a))); Q[k].append(q)
        if extra: H["rule"].append(int(c.grasp(s, *rule(im)[:3]))); H["perfect"].append(int(c.grasp(s, *world(s, *TAUGHT), s.yaw)))
    return H, Q
def test(ci):
    f = f"{O}/test_{ci}.json"
    if os.path.exists(f): return
    t = time.time(); nets = {f"{a}_{s}": get(a, s) for a in ARMS for s in SEEDS}; k, i = CONDS[ci]; n = 600 if k in ("Site", "Same as training") else 200
    H, Q = trials(Cell(), np.random.default_rng([99, ci]), maker(k, i), n, nets); json.dump(dict(cond=k, level=i, n=n, H=H, Q=Q), open(f, "w")); print("test", k, i, {a: round(float(np.mean([H[f'{a}_{s}'] for s in SEEDS])), 2) for a in ARMS}, "rule", np.mean(H["rule"]).round(2), "perfect", np.mean(H["perfect"]).round(2), round(time.time() - t), flush=True)
NS = (50, 200, 800)
def tune(arm, seed):                                                       # learn from site trials: the policy's own picks, half of them jittered; then retrain
    f = f"{O}/tune_{arm}_{seed}.json"
    if os.path.exists(f): return
    t = time.time(); c = Cell(); r = np.random.default_rng([7, seed, len(arm)]); base = get("clean" if arm == "scratch" else arm, seed); im, g, y = [], [], []
    for n in range(max(NS)):
        s = site(r); a = c.picture(s, r); im.append(norm(a))
        if arm == "scratch": q = grasps(r, s, 1)[0]
        else:
            q = choose(base, a)[:3]
            if n % 2: q = (q[0] + r.normal(0, .006), q[1] + r.normal(0, .006), q[2] + r.normal(0, .25))
        g.append(q); y.append(c.grasp(s, *q))
    nets = {}
    for n in NS:
        D2 = dict(im=np.array(im[:n]), k=np.arange(n), g=np.array(g[:n], np.float32), y=np.array(y[:n]))
        nets[str(n)] = fit(init(jax.random.key(100 + seed)), None, np.random.default_rng([seed, n]), 1200, D2=D2) if arm == "scratch" else fit(base, load(arm), np.random.default_rng([seed, n]), 500, 3e-4, D2=D2)
    H, Q = trials(c, np.random.default_rng([98, seed]), site, 400, nets, False); json.dump(dict(H=H, Q=Q, y=[int(v) for v in y]), open(f, "w")); print("tune", arm, seed, {k: round(float(np.mean(v)), 2) for k, v in H.items()}, round(time.time() - t), flush=True)
def own(arm):                                                              # each robot on fresh scenes of the kind it was trained on
    f = f"{O}/own_{arm}.json"
    if os.path.exists(f): return
    H, Q = trials(Cell(), np.random.default_rng([96, list(ARMS).index(arm)]), ARMS[arm], 200, {str(s): get(arm, s) for s in SEEDS}, False); json.dump(dict(H=H, Q=Q), open(f, "w")); print("own", arm, np.mean(list(H.values())).round(3), "sure", np.mean(list(Q.values())).round(3), flush=True)
if __name__ == "__main__":                                                 # start it once for each processor core: each job is taken by whoever is free
    import time as _t
    nets = [f"{O}/net_{a}_{s}.pkl" for a in ARMS for s in SEEDS]
    jobs = [(data, (a,), []) for a in ARMS] + [(train, (a, s), [f"{O}/data_{a}.npz"]) for s in SEEDS for a in ARMS] + [(test, (i,), nets) for i in [len(CONDS) - 1, 0] + list(range(1, len(CONDS) - 1))] + [(own, (a,), nets) for a in ARMS]
    jobs += [(tune, (a, s), [f"{O}/net_{'clean' if a == 'scratch' else a}_{s}.pkl", f"{O}/data_{'clean' if a == 'scratch' else a}.npz"]) for s in SEEDS for a in ("clean", "scratch", "mech")]
    while jobs:
        for j in jobs:
            if all(os.path.exists(p) for p in j[2]):
                jobs.remove(j)
                try: os.close(os.open(f"{O}/lock_{j[0].__name__}_{'_'.join(map(str, j[1]))}", os.O_CREAT | os.O_EXCL))
                except FileExistsError: break
                j[0](*j[1]); break
        else: _t.sleep(3)
    print("finished", flush=True)
