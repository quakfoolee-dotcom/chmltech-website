"""CFD series Part 2: exports the solved backward-facing step (fine mesh) to a regular node grid for the browser,
and writes results.json with every number the article quotes.
Usage: python3 export.py      (needs run_f and run_m solved by make_case.py + simpleFoam)
"""
import json, os, re, base64
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from post import load, points, points_first_cell, wall_grad
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(ROOT, "assets", "data", "cfd", "part2"); os.makedirs(OUT, exist_ok=True)
GART = dict(low=6.10, up_s=4.85, up_r=10.48)

def log_info(case):
    s = open(os.path.join(HERE, case, "log.simpleFoam")).read()
    it = int(re.findall(r"SIMPLE solution converged in (\d+) iterations", s)[0])
    ru = float(re.findall(r"Solving for Ux, Initial residual = ([0-9.e+-]+)", s)[-1])
    rv = float(re.findall(r"Solving for Uy, Initial residual = ([0-9.e+-]+)", s)[-1])
    rp = float(re.findall(r"Solving for p, Initial residual = ([0-9.e+-]+)", s)[-1])
    return dict(iters=it, res_ux=ru, res_uy=rv, res_p=rp)

res = {}
for case, nx, nyh in (("run_m", 600, 20), ("run_f", 1200, 40)):
    t, x, y, u, v, P = load(os.path.join(HERE, case), nx, nyh)
    low, up = points(x, u)
    l1, u1 = points_first_cell(x, u)
    res[case] = dict(first_cell=dict(low=l1[1], up_s=u1[0], up_r=u1[1]), cells=nx * 2 * nyh, nx=nx, ny=2 * nyh, dx=30 / nx, dy=1 / (2 * nyh), corner=low[0], low=low[1], up_s=up[0], up_r=up[1], **log_info(case))
F = res["run_f"]; M = res["run_m"]
F["restart_from"] = "run_m (mapFields)"

# fine-mesh fields, extended with the walls and the inlet so the interpolation honours the boundary conditions
t, x, y, u, v, P = load(os.path.join(HERE, "run_f"), 1200, 40)
xe = np.concatenate([[0.0], x, [30.0]]); ye = np.concatenate([[-0.5], y, [0.5]])
def ext(f, inlet, outlet_copy=True):
    g = np.zeros((len(ye), len(xe))); g[1:-1, 1:-1] = f
    g[1:-1, -1] = f[:, -1]                      # outlet: zero gradient
    g[1:-1, 0] = inlet                          # x = 0: step face (0) or inlet profile
    return g                                    # walls y = -0.5, 0.5: 0 (no slip)
uin = np.where(y > 0, 24 * y * (0.5 - y), 0.0)
Ue, Ve = ext(u, uin), ext(v, 0 * y)
Pe = ext(P, P[:, 0]); Pe[0, :] = Pe[1, :]; Pe[-1, :] = Pe[-2, :]   # pressure: zero gradient at walls and inlet
Pe[0, 0] = Pe[1, 1]; Pe[-1, 0] = Pe[-2, 1]; Pe[0, -1] = Pe[1, -2]; Pe[-1, -1] = Pe[-2, -2]
XN = np.round(np.arange(0, 20.0001, 0.05), 4); YN = np.round(np.arange(-0.5, 0.50001, 0.025), 4)
gx, gy = np.meshgrid(XN, YN)
pts = np.stack([gy.ravel(), gx.ravel()], -1)
def interp(g): return RegularGridInterpolator((ye, xe), g)(pts).reshape(len(YN), len(XN))
un, vn, pn = interp(Ue), interp(Ve), interp(Pe)
pn = pn - pn[:, -1].mean()                     # pressure relative to the x = 20 section
SC = 20000.0
def b64(a): return base64.b64encode(np.round(a * SC).astype("<i2").tobytes()).decode()
data = dict(note="Laminar flow over a backward-facing step, Re = 800 (Gartling 1990 test case), OpenFOAM v1912 simpleFoam, "
                 "fine mesh 1200 x 80 cells, interpolated to nodes. Lengths in channel heights H, velocity in mean inlet velocity U, "
                 "kinematic pressure p/rho in U^2, relative to x = 20. Arrays: little-endian int16 / scale, row-major, rows y from -0.5.",
            nx=len(XN), ny=len(YN), x0=0, dx=0.05, y0=-0.5, dy=0.025, scale=SC, u=b64(un), v=b64(vn), p=b64(pn),
            res=dict(low=round(F["low"], 2), up_s=round(F["up_s"], 2), up_r=round(F["up_r"], 2), corner=round(F["corner"], 2)),
            gart=GART, cells=F['cells'], prise=round(float(P[:, np.argmin(abs(x - 20))].mean() - P[y > 0, 0].mean()), 3))
json.dump(data, open(os.path.join(OUT, "bfs.json"), "w"), separators=(",", ":"))

sp = np.hypot(u, v); iu = np.unravel_index(u.argmin(), u.shape)
# centreline pressure (kinematic) and where it peaks
jc = np.argmin(abs(y - 0.0)); pc = P[np.argmin(abs(y - 0.25))]
R = dict(fine=F, medium=M, gartling=GART,
         err_pct={k: round(100 * (F[k] - GART[k]) / GART[k], 2) for k in GART},
         err_pct_medium={k: round(100 * (M[k] - GART[k]) / GART[k], 2) for k in GART},
         low_step_heights=round(F["low"] / 0.5, 2),
         up_len=round(F["up_r"] - F["up_s"], 2),
         umax=round(float(sp.max()), 3), urev_max=float(-u.min()), urev_x=round(float(x[iu[1]]), 2), urev_y=round(float(y[iu[0]]), 2),
         urev_frac_of_peak=round(float(-u.min() / sp.max()), 3),
         p_rise=round(float(P[:, np.argmin(abs(x - 20))].mean() - P[y > 0, 0].mean()), 4),
         p_min=round(float(P.min() - P[:, np.argmin(abs(x - 20))].mean()), 4),
         p_min_x=round(float(x[np.unravel_index(P.argmin(), P.shape)[1]]), 2),
         grid=dict(nx=len(XN), ny=len(YN), dx=0.05, dy=0.025), size_kb=round(os.path.getsize(os.path.join(OUT, "bfs.json")) / 1024, 1))
# wall-adjacent axial velocity along both walls, for the static line-plot figure (every 4th fine cell to x = 16)
k = x <= 16.0
h = 1 / 80; nu = 1 / 800      # wall shear tau_w / (rho U^2) = nu du/dd, d = distance from the wall: positive = downstream on both walls
R["wall"] = dict(x=[round(a, 3) for a in x[k][::4]], low=[round(float(a), 6) for a in nu * wall_grad(u[0], u[1], h)[k][::4]],
                 up=[round(float(a), 6) for a in nu * wall_grad(u[-1], u[-2], h)[k][::4]], method="second-order wall gradient")
json.dump(R, open(os.path.join(HERE, "results.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in R.items() if k != "wall"}, indent=1))

# reverse-flow regions (u < 0) for the static geometry figure: per column every 0.1 H to x = 14, the y-intervals
rev = []
for i in range(0, len(x), 4):
    if x[i] > 14: break
    neg = u[:, i] < 0; iv = []; j = 0
    while j < len(y):
        if neg[j]:
            k0 = j
            while j < len(y) and neg[j]: j += 1
            iv.append([round(float(y[k0] - 0.5 / 80), 4), round(float(y[j - 1] + 0.5 / 80), 4)])
        j += 1
    rev.append([round(float(x[i]), 4), iv])
R["rev"] = rev
lowb = [(float(x[i]), float(y[(u[:, i] < 0) & (y < 0)].max() + 0.5)) for i in range(len(x)) if x[i] > 0.3 and (u[:, i][y < 0] < 0).any()]
upb = [(float(x[i]), float(0.5 - y[(u[:, i] < 0) & (y > 0)].min())) for i in range(len(x)) if (u[:, i][y > 0] < 0).any()]
R["low_thick"] = [round(a, 2) for a in max(lowb, key=lambda a: a[1])]
R["up_thick"] = [round(a, 2) for a in max(upb, key=lambda a: a[1])]
json.dump(R, open(os.path.join(HERE, "results.json"), "w"), indent=1)
print("thick", R["low_thick"], R["up_thick"])
