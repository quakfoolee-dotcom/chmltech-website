"""1D steady convection-diffusion, PINN against finite differences (Chmltech Online Journal, Vol. 106, PINN paper).

Problem: c' = c''/Pe on 0 < x < 1, c(0) = 0, c(1) = 1. Exact: c = (exp(Pe x) - 1)/(exp(Pe) - 1), a boundary layer of
thickness about 1/Pe at x = 1. The residual is written in the normalised form c' - c''/Pe, as a careful user would.

PINN: fully connected tanh network x -> c, soft boundary conditions, Adam then L-BFGS, CPU only, one thread per run.
FD: second-order central and first-order upwind differences on uniform grids (scipy sparse solve).
Inverse: Pe unknown, learnt from sparse noisy measurements of c; the conventional route fits Pe to the same data with
the exact forward model (equivalent to a converged FD solve) and a bounded scalar minimiser.

Usage: python3 pinn1d.py fwd <tag> <Pe> <seed> [n=201 width=32 depth=3 lr=1e-3 adam=5000 lbfgs=2000]
       python3 pinn1d.py fd                       (all FD runs -> runs/fd1d.json)
       python3 pinn1d.py inv <tag> <seed> <draw>  (PINN inverse)
       python3 pinn1d.py invfit                   (conventional inverse for all draws -> runs/inv1d_fit.json)
Each run writes runs/<tag>.json and is skipped if that file exists (resumable).
"""
import json, math, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "runs")
XT = np.linspace(0, 1, 2001)                    # test points
PE_INV, NOISE, NDATA = 8.0, 0.01, 12


def exact(x, pe):
    x = np.asarray(x, float)
    if pe < 1e-9: return x
    return np.expm1(pe * x) / np.expm1(pe) if pe < 600 else np.exp(pe * (x - 1.0))


def errs(c, pe):
    e = exact(XT, pe)
    return dict(l2_rel=float(np.linalg.norm(c - e) / np.linalg.norm(e)), max_abs=float(np.max(np.abs(c - e))),
                rms_abs=float(np.sqrt(np.mean((c - e) ** 2))))


def net(width, depth):
    import torch
    L = [torch.nn.Linear(1, width), torch.nn.Tanh()]
    for _ in range(depth - 1): L += [torch.nn.Linear(width, width), torch.nn.Tanh()]
    L += [torch.nn.Linear(width, 1)]
    return torch.nn.Sequential(*L).double()


def train(model, loss_fn, params, lr, adam, lbfgs, hist):
    import torch
    opt = torch.optim.Adam(params, lr=lr)
    for i in range(adam):
        opt.zero_grad(); L = loss_fn(); L.backward(); opt.step()
        if i % 50 == 0: hist.append([i, float(L.detach())])
    if lbfgs:
        opt2 = torch.optim.LBFGS(params, lr=1.0, max_iter=lbfgs, max_eval=int(lbfgs * 1.25), tolerance_grad=1e-12,
                                 tolerance_change=1e-15, history_size=50, line_search_fn="strong_wolfe")
        cnt = [0]
        def closure():
            opt2.zero_grad(); L = loss_fn(); L.backward(); cnt[0] += 1
            if cnt[0] % 50 == 0: hist.append([adam + cnt[0], float(L.detach())])
            return L
        opt2.step(closure)
        hist.append([adam + cnt[0], float(loss_fn().detach())])


def fwd(tag, pe, seed, n=201, width=32, depth=3, lr=1e-3, adam=5000, lbfgs=2000, mode=0):
    """mode 0: plain (soft boundary conditions, even points); 1: hard boundary conditions c = x + x(1 - x) N(x);
    2: points clustered towards x = 1 (x = 1 - (1 - s)^3), soft conditions; 3: hard conditions and clustered points"""
    out = os.path.join(RUNS, tag + ".json")
    if os.path.exists(out): return
    import torch
    torch.set_num_threads(1); torch.manual_seed(seed); np.random.seed(seed)
    m = net(width, depth)
    sx = torch.linspace(0, 1, n, dtype=torch.float64)
    if mode in (2, 3): sx = 1 - (1 - sx) ** 3
    x = sx.reshape(-1, 1).requires_grad_(True)
    xb = torch.tensor([[0.0], [1.0]], dtype=torch.float64); cb = torch.tensor([[0.0], [1.0]], dtype=torch.float64)
    hard = mode in (1, 3)
    C = (lambda z: z + z * (1 - z) * m(z)) if hard else m
    def loss():
        c = C(x); g = torch.autograd.grad(c.sum(), x, create_graph=True)[0]
        g2 = torch.autograd.grad(g.sum(), x, create_graph=True)[0]
        r = g - g2 / pe
        return (r ** 2).mean() + (0 if hard else ((m(xb) - cb) ** 2).mean())
    hist = []; t0, w0 = time.process_time(), time.time()
    train(m, loss, list(m.parameters()), lr, adam, lbfgs, hist)
    cpu, wall = time.process_time() - t0, time.time() - w0
    with torch.no_grad(): c = C(torch.tensor(XT, dtype=torch.float64).reshape(-1, 1)).numpy().ravel()
    r = dict(tag=tag, kind="pinn1d", Pe=pe, seed=seed, n=n, width=width, depth=depth, lr=lr, adam=adam, lbfgs=lbfgs, mode=mode,
             params=sum(p.numel() for p in m.parameters()), cpu_s=round(cpu, 2), wall_s=round(wall, 2), final_loss=hist[-1][1],
             history=hist, **errs(c, pe), profile=[float(v) for v in c[::20]])
    json.dump(r, open(out, "w"))


def fd_solve(pe, n, scheme):
    import scipy.sparse as sp, scipy.sparse.linalg as spl
    h = 1.0 / (n - 1); m = n - 2
    D = 1.0 / pe
    if scheme == "central": lo, di, up = -D / h**2 - 1 / (2 * h), 2 * D / h**2, -D / h**2 + 1 / (2 * h)
    else: lo, di, up = -D / h**2 - 1 / h, 2 * D / h**2 + 1 / h, -D / h**2
    A = sp.diags([lo * np.ones(m - 1), di * np.ones(m), up * np.ones(m - 1)], [-1, 0, 1], format="csc")
    b = np.zeros(m); b[-1] -= up * 1.0
    return np.concatenate([[0.0], spl.spsolve(A, b), [1.0]])


def fd_all():
    out = []
    for pe in (1.0, 10.0, 50.0, 200.0):
        for scheme in ("central", "upwind"):
            for n in (11, 21, 41, 81, 161, 321, 641, 1281, 2561, 5121):
                fd_solve(pe, n, scheme)                        # warm-up call, not timed
                t0 = time.process_time(); reps = 0
                while True:
                    c = fd_solve(pe, n, scheme); reps += 1
                    if time.process_time() - t0 > 0.2: break
                cpu = (time.process_time() - t0) / reps
                ci = np.interp(XT, np.linspace(0, 1, n), c)        # piecewise-linear between nodes
                e = exact(np.linspace(0, 1, n), pe)
                out.append(dict(Pe=pe, scheme=scheme, n=n, cpu_s=cpu, node_max_abs=float(np.max(np.abs(c - e))),
                                oscillates=bool(np.any(np.diff(c) < -1e-12)), **errs(ci, pe)))
    json.dump(out, open(os.path.join(RUNS, "fd1d.json"), "w"), indent=1)


def data(draw):
    rng = np.random.default_rng(1000 + draw)
    xd = np.sort(rng.uniform(0.05, 0.95, NDATA))
    cd = exact(xd, PE_INV) + rng.normal(0, NOISE, NDATA)
    return xd, cd


def inv(tag, seed, draw, n=201, width=32, depth=3, lr=1e-3, adam=5000, lbfgs=2000, pe0=2.0):
    out = os.path.join(RUNS, tag + ".json")
    if os.path.exists(out): return
    import torch
    torch.set_num_threads(1); torch.manual_seed(seed)
    m = net(width, depth); lpe = torch.nn.Parameter(torch.tensor(math.log(pe0), dtype=torch.float64))
    xd, cd = data(draw)
    X = torch.tensor(xd, dtype=torch.float64).reshape(-1, 1); C = torch.tensor(cd, dtype=torch.float64).reshape(-1, 1)
    x = torch.linspace(0, 1, n, dtype=torch.float64).reshape(-1, 1).requires_grad_(True)
    xb = torch.tensor([[0.0], [1.0]], dtype=torch.float64); cb = torch.tensor([[0.0], [1.0]], dtype=torch.float64)
    pes = []
    def loss():
        c = m(x); g = torch.autograd.grad(c.sum(), x, create_graph=True)[0]
        g2 = torch.autograd.grad(g.sum(), x, create_graph=True)[0]
        r = g - g2 / torch.exp(lpe)
        return (r ** 2).mean() + ((m(xb) - cb) ** 2).mean() + ((m(X) - C) ** 2).mean()
    hist = []; t0, w0 = time.process_time(), time.time()
    train(m, loss, list(m.parameters()) + [lpe], lr, adam, lbfgs, hist)
    cpu, wall = time.process_time() - t0, time.time() - w0
    pe = float(torch.exp(lpe))
    with torch.no_grad(): c = m(torch.tensor(XT, dtype=torch.float64).reshape(-1, 1)).numpy().ravel()
    r = dict(tag=tag, kind="inv1d", seed=seed, draw=draw, Pe_true=PE_INV, Pe_est=pe, err_pct=100 * (pe / PE_INV - 1),
             noise=NOISE, ndata=NDATA, cpu_s=round(cpu, 2), wall_s=round(wall, 2), history=hist, **errs(c, PE_INV))
    json.dump(r, open(out, "w"))


def invfit():
    from scipy.optimize import minimize_scalar
    out = []
    for draw in range(3):
        xd, cd = data(draw)
        t0 = time.process_time(); reps = 0
        while True:
            f = lambda lp: float(np.sum((exact(xd, math.exp(lp)) - cd) ** 2))
            res = minimize_scalar(f, bounds=(math.log(0.1), math.log(200.0)), method="bounded", options=dict(xatol=1e-8)); reps += 1
            if time.process_time() - t0 > 0.2: break
        cpu = (time.process_time() - t0) / reps
        pe = math.exp(res.x)
        # standard error of Pe from the local curvature of the least-squares objective (Gauss-Newton)
        h = 1e-4; J = (exact(xd, pe * (1 + h)) - exact(xd, pe * (1 - h))) / (2 * h * pe)
        s2 = res.fun / (NDATA - 1); se = math.sqrt(s2 / float(J @ J))
        # the same fit with a finite-difference forward model (central, 201 nodes), as a solver-in-the-loop check
        g = lambda p: np.interp(xd, np.linspace(0, 1, 201), fd_solve(p, 201, "central"))
        r2 = minimize_scalar(lambda lp: float(np.sum((g(math.exp(lp)) - cd) ** 2)), bounds=(math.log(0.1), math.log(200.0)),
                             method="bounded", options=dict(xatol=1e-8))
        out.append(dict(draw=draw, Pe_est=pe, err_pct=100 * (pe / PE_INV - 1), se=se, nfev=int(res.nfev), cpu_s=cpu,
                        Pe_est_fd=math.exp(r2.x), nfev_fd=int(r2.nfev)))
    json.dump(out, open(os.path.join(RUNS, "inv1d_fit.json"), "w"), indent=1)


if __name__ == "__main__":
    a = sys.argv[1:]
    kw = {k: (float(v) if k == "lr" else int(v)) for k, v in (s.split("=") for s in a if "=" in s)}
    a = [s for s in a if "=" not in s]
    if a[0] == "fwd": fwd(a[1], float(a[2]), int(a[3]), **kw)
    elif a[0] == "fd": fd_all()
    elif a[0] == "inv": inv(a[1], int(a[2]), int(a[3]), **kw)
    elif a[0] == "invfit": invfit()
