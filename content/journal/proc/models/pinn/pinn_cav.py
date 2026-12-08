"""PINN for the lid-driven cavity at Re = 100 (steady incompressible Navier-Stokes), forward and inverse.

Network (x, y) -> (u, v, p), 5 hidden layers of 50 tanh units, float32, CPU only, one thread per run.
Loss: mean squared x- and y-momentum and continuity residuals at 2,500 random interior points (resampled every 1,000 Adam
steps) + w_bc x mean squared error of u, v on the walls (lid u = 1, corners excluded) [+ data misfit for the inverse].
Training: Adam (1e-3, then 1e-4 after step 10,000) for 15,000 steps, then L-BFGS for up to 2,000 iterations.
Runs are resumable: a run trains for at most BUDGET wall seconds per call, checkpoints, and exits with status 3 if
unfinished; calling it again continues. CPU time is summed over calls (time.process_time).

Usage: python3 pinn_cav.py <config> <seed>     config: base (w_bc 1), bc10 (w_bc 10), long (as base, L-BFGS up to
                                               10,000 iterations), inv (nu unknown, from
                                               runs/inv_cav_data.json, initial guess nu = 0.02, i.e. Re 50)
Result: runs/cav_<config>_s<seed>.json and .npz (fields on a 51 x 51 grid)
"""
import json, math, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "runs")
BUDGET = float(os.environ.get("PINN_BUDGET", 480))
NU = 0.01
CFG = {"base": dict(w_bc=1.0), "bc10": dict(w_bc=10.0), "inv": dict(w_bc=1.0, inverse=True),
       "long": dict(w_bc=1.0, lbfgs=10000),    # long: as base, with an L-BFGS cap of 10,000 evaluations
       "invlong": dict(w_bc=1.0, inverse=True, lbfgs=10000)}   # invlong: as inv, with the same higher cap
ADAM, LR_DROP, LBFGS, NINT, NB, RESAMPLE = 15000, 10000, 2000, 2500, 101, 1000


def build(seed):
    import torch
    torch.manual_seed(seed)
    L = [torch.nn.Linear(2, 50), torch.nn.Tanh()]
    for _ in range(4): L += [torch.nn.Linear(50, 50), torch.nn.Tanh()]
    L += [torch.nn.Linear(50, 3)]
    return torch.nn.Sequential(*L)


def main(cfg, seed):
    import torch
    torch.set_num_threads(1)
    tag = f"cav_{cfg}_s{seed}"; out = os.path.join(RUNS, tag + ".json"); ck = os.path.join(RUNS, tag + ".pt")
    if os.path.exists(out): return 0
    C = CFG[cfg]; inverse = C.get("inverse", False)
    m = build(seed)
    lnu = torch.nn.Parameter(torch.tensor(math.log(0.02 if inverse else NU)))
    params = list(m.parameters()) + ([lnu] if inverse else [])
    opt = torch.optim.Adam(params, lr=1e-3)
    gen = torch.Generator().manual_seed(1000 + seed)
    st = dict(step=0, lb=0, cpu=0.0, wall=0.0, hist=[], nu_hist=[])
    if os.path.exists(ck):
        s = torch.load(ck, weights_only=False)
        m.load_state_dict(s["model"]); opt.load_state_dict(s["opt"]); gen.set_state(s["gen"]); st = s["st"]
        with torch.no_grad(): lnu.copy_(s["lnu"])
    t = torch.linspace(0, 1, NB + 2)[1:-1]
    z, o = torch.zeros(NB), torch.ones(NB)
    XB = torch.cat([torch.stack([t, o], 1), torch.stack([t, z], 1), torch.stack([z, t], 1), torch.stack([o, t], 1)])
    UB = torch.cat([torch.stack([o, z], 1)] + [torch.stack([z, z], 1)] * 3)
    if inverse:
        D = json.load(open(os.path.join(RUNS, "inv_cav_data.json")))
        XD = torch.tensor(np.column_stack([D["x"], D["y"]]), dtype=torch.float32)
        UD = torch.tensor(np.column_stack([D["u"], D["v"]]), dtype=torch.float32)
    def pts():
        g = torch.Generator().manual_seed(int(1000 * seed + st["step"] // RESAMPLE))
        return torch.rand(NINT, 2, generator=g).requires_grad_(True)
    X = pts()
    def loss():
        out = m(X); u, v, p = out[:, 0:1], out[:, 1:2], out[:, 2:3]
        gr = lambda f: torch.autograd.grad(f.sum(), X, create_graph=True)[0]
        du, dv, dp = gr(u), gr(v), gr(p)
        ux, uy, vx, vy = du[:, 0:1], du[:, 1:2], dv[:, 0:1], dv[:, 1:2]
        uxx, uyy = gr(ux)[:, 0:1], gr(uy)[:, 1:2]; vxx, vyy = gr(vx)[:, 0:1], gr(vy)[:, 1:2]
        nu = torch.exp(lnu)
        rx = u * ux + v * uy + dp[:, 0:1] - nu * (uxx + uyy)
        ry = u * vx + v * vy + dp[:, 1:2] - nu * (vxx + vyy)
        rc = ux + vy
        Lp = (rx ** 2).mean() + (ry ** 2).mean() + (rc ** 2).mean()
        Lb = ((m(XB)[:, :2] - UB) ** 2).mean()
        L = Lp + C["w_bc"] * Lb
        if inverse: L = L + ((m(XD)[:, :2] - UD) ** 2).mean()
        return L, Lp, Lb
    def save():
        torch.save(dict(model=m.state_dict(), opt=opt.state_dict(), gen=gen.get_state(), st=st, lnu=lnu.detach()), ck)
    t0, w0 = time.process_time(), time.time()
    def tick():
        st["cpu"] += time.process_time() - tick.t; st["wall"] += time.time() - tick.w; tick.t, tick.w = time.process_time(), time.time()
    tick.t, tick.w = t0, w0
    while st["step"] < ADAM:
        if st["step"] % RESAMPLE == 0: X = pts()
        for gp in opt.param_groups: gp["lr"] = 1e-3 if st["step"] < LR_DROP else 1e-4
        opt.zero_grad(); L, Lp, Lb = loss(); L.backward(); opt.step(); st["step"] += 1
        if st["step"] % 100 == 0:
            st["hist"].append([st["step"], float(L.detach()), float(Lp.detach()), float(Lb.detach())])
            if inverse: st["nu_hist"].append([st["step"], float(torch.exp(lnu.detach()))])
        if st["step"] % 1000 == 0:
            tick(); save()
            if time.time() - w0 > BUDGET: return 3
    X = pts()   # fixed points for L-BFGS
    NLB = C.get("lbfgs", LBFGS)
    while st["lb"] < NLB:
        opt2 = torch.optim.LBFGS(params, lr=1.0, max_iter=250, max_eval=320, tolerance_grad=1e-9, tolerance_change=1e-12,
                                 history_size=50, line_search_fn="strong_wolfe")
        cnt = [0]
        def closure():
            opt2.zero_grad(); L, _, _ = loss(); L.backward(); cnt[0] += 1; return L
        opt2.step(closure)
        L, Lp, Lb = loss(); st["lb"] += max(cnt[0], 1)
        st["hist"].append([ADAM + st["lb"], float(L.detach()), float(Lp.detach()), float(Lb.detach())])
        if inverse: st["nu_hist"].append([ADAM + st["lb"], float(torch.exp(lnu.detach()))])
        tick(); save()
        if cnt[0] < 250: break               # converged within the chunk
        if time.time() - w0 > BUDGET and st["lb"] < NLB: return 3
    tick()
    # ---- evaluate ----
    sys.path.insert(0, HERE); import cav_foam as cf
    g = np.linspace(0, 1, 51); GX, GY = np.meshgrid(g, g)
    with torch.no_grad():
        P = torch.tensor(np.column_stack([GX.ravel(), GY.ravel()]), dtype=torch.float32)
        O = m(P).numpy(); U51, V51, P51 = (O[:, k].reshape(51, 51) for k in range(3))
        gi = (np.arange(100) + 0.5) / 100; IX, IY = np.meshgrid(gi, gi)
        Oi = m(torch.tensor(np.column_stack([IX.ravel(), IY.ravel()]), dtype=torch.float32)).numpy()
        gy = np.array([q[0] for q in cf.GHIA100_U]); gu = np.array([q[1] for q in cf.GHIA100_U])
        uc = m(torch.tensor(np.column_stack([0.5 * np.ones_like(gy), gy]), dtype=torch.float32)).numpy()[:, 0]
        ys = np.linspace(0.02, 0.98, 961)
        prof = m(torch.tensor(np.column_stack([0.5 * np.ones_like(ys), ys]), dtype=torch.float32)).numpy()[:, 0]
    ur, vr = cf.interp("re100_n128", IX.ravel(), IY.ravel())
    sp = lambda a, b: np.sqrt(a ** 2 + b ** 2)
    l2 = float(np.linalg.norm(sp(Oi[:, 0] - ur, Oi[:, 1] - vr)) / np.linalg.norm(sp(ur, vr)))
    inner = (gy > 0) & (gy < 1); k = int(np.argmin(prof))
    # error near walls (outer 10% band) against the interior
    band = (np.minimum.reduce([IX.ravel(), IY.ravel(), 1 - IX.ravel(), 1 - IY.ravel()]) < 0.1)
    def rel(mask): return float(np.linalg.norm(sp(Oi[mask, 0] - ur[mask], Oi[mask, 1] - vr[mask])) / np.linalg.norm(sp(ur[mask], vr[mask])))
    top = IY.ravel() > 0.9
    np.savez_compressed(os.path.join(RUNS, tag + ".npz"), u=U51, v=V51, p=P51)
    r = dict(tag=tag, config=cfg, seed=seed, w_bc=C["w_bc"], inverse=inverse, cpu_s=round(st["cpu"], 1), wall_s=round(st["wall"], 1),
             adam=ADAM, lbfgs_iter=st["lb"], nint=NINT, params=sum(p.numel() for p in m.parameters()),
             final_loss=st["hist"][-1][1], final_pde=st["hist"][-1][2], final_bc=st["hist"][-1][3],
             l2_vs_foam128=l2, l2_wall_band=rel(band), l2_interior=rel(~band), l2_top_band=rel(top),
             ghia_rms=float(np.sqrt(np.mean((uc[inner] - gu[inner]) ** 2))), ghia_max=float(np.max(np.abs(uc[inner] - gu[inner]))),
             umin=float(prof[k]), umin_at=float(ys[k]), u_ghia_pts=[float(a) for a in uc], history=st["hist"])
    if inverse:
        nu = float(torch.exp(lnu.detach())); r.update(nu_est=nu, Re_est=1 / nu, err_pct=100 * ((1 / nu) / 100 - 1), nu_hist=st["nu_hist"])
    json.dump(r, open(out, "w"))
    os.remove(ck)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], int(sys.argv[2])))
