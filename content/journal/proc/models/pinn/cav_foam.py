"""Lid-driven cavity at Re = 100 with OpenFOAM v1912 (simpleFoam, laminar, steady): the conventional solver for the PINN paper.

Same set-up as CFD series Part 3 and the Issue 31 study (bounded linearUpwind, GAMG, residuals 1e-8 p / 1e-9 U), with
nu = U L / Re. Case names: re<Re>_n<N>, e.g. re100_n64. Solver CPU time is the log's last ExecutionTime (one core).
Fields are written ascii; post() saves cell-centre u, v to cases/<name>/field.npz and the centreline profiles.
Also the conventional inverse problem: find Re (i.e. nu) whose solution best matches sparse noisy velocity data, by a
bounded scalar search over log(nu) with one OpenFOAM solve per evaluation.

Usage: python3 cav_foam.py run <name> [...] ; python3 cav_foam.py post <name> [...] ; python3 cav_foam.py invsearch [n [nf]]
(needs: source /usr/share/openfoam/etc/bashrc, done internally)
"""
import json, math, os, re, shutil, subprocess, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(HERE, "cases")
H = "FoamFile { version 2.0; format ascii; class %s; object %s; }\n"
# Ghia, Ghia & Shin (1982), Table I, Re = 100: u on the vertical centreline (same transcription as Issue 27, models/lbm)
GHIA100_U = [[1.0, 1.0], [0.9766, 0.84123], [0.9688, 0.78871], [0.9609, 0.73722], [0.9531, 0.68717], [0.8516, 0.23151],
             [0.7344, 0.00332], [0.6172, -0.13641], [0.5, -0.20581], [0.4531, -0.21090], [0.2813, -0.15662],
             [0.1719, -0.10150], [0.1016, -0.06434], [0.0703, -0.04775], [0.0625, -0.04192], [0.0547, -0.03717], [0.0, 0.0]]


def parse(name):
    m = re.fullmatch(r"re([0-9.]+)_n(\d+)", name)
    if not m: raise SystemExit(f"bad case name {name}")
    return float(m.group(1)), int(m.group(2))


def write_case(name, d):
    re_, n = parse(name)
    shutil.rmtree(d, ignore_errors=True)
    for x in ("0", "constant", "system"): os.makedirs(os.path.join(d, x))
    W = lambda p, t: open(os.path.join(d, p), "w").write(t)
    W("system/blockMeshDict", H % ("dictionary", "blockMeshDict") + f"""convertToMeters 1;
vertices ((0 0 0)(1 0 0)(1 1 0)(0 1 0)(0 0 0.01)(1 0 0.01)(1 1 0.01)(0 1 0.01));
blocks (hex (0 1 2 3 4 5 6 7) ({n} {n} 1) simpleGrading (1 1 1));
boundary (
 movingWall {{ type wall; faces ((3 7 6 2)); }}
 fixedWalls {{ type wall; faces ((0 4 7 3)(2 6 5 1)(1 5 4 0)); }}
 frontAndBack {{ type empty; faces ((0 3 2 1)(4 5 6 7)); }}
);
""")
    W("system/controlDict", H % ("dictionary", "controlDict") + """application simpleFoam; startFrom latestTime; startTime 0;
stopAt endTime; endTime 200000; deltaT 1; writeControl timeStep; writeInterval 2000; purgeWrite 1;
writeFormat ascii; writePrecision 12; writeCompression off; timeFormat general; timePrecision 8; runTimeModifiable false;
""")
    W("system/fvSchemes", H % ("dictionary", "fvSchemes") + """ddtSchemes { default steadyState; }
gradSchemes { default Gauss linear; }
divSchemes { default none; div(phi,U) bounded Gauss linearUpwind grad(U); div((nuEff*dev2(T(grad(U))))) Gauss linear; }
laplacianSchemes { default Gauss linear corrected; }
interpolationSchemes { default linear; }
snGradSchemes { default corrected; }
""")
    W("system/fvSolution", H % ("dictionary", "fvSolution") + """solvers {
 p { solver GAMG; smoother GaussSeidel; tolerance 1e-10; relTol 0.05; minIter 1; }
 U { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-11; relTol 0.1; minIter 1; } }
SIMPLE { consistent yes; nNonOrthogonalCorrectors 0; pRefCell 0; pRefValue 0;
 residualControl { p 1e-8; U 1e-9; } }
relaxationFactors { equations { U 0.9; } fields { p 1; } }
""")
    W("constant/transportProperties", H % ("dictionary", "transportProperties") + "transportModel Newtonian;\nnu %.10g;\n" % (1.0 / re_))
    W("constant/turbulenceProperties", H % ("dictionary", "turbulenceProperties") + "simulationType laminar;\n")
    W("0/U", H % ("volVectorField", "U") + """dimensions [0 1 -1 0 0 0 0]; internalField uniform (0 0 0);
boundaryField { movingWall { type fixedValue; value uniform (1 0 0); } fixedWalls { type noSlip; } frontAndBack { type empty; } }
""")
    W("0/p", H % ("volScalarField", "p") + """dimensions [0 2 -2 0 0 0 0]; internalField uniform 0;
boundaryField { movingWall { type zeroGradient; } fixedWalls { type zeroGradient; } frontAndBack { type empty; } }
""")


def sh(cmd, d):
    return subprocess.run(["bash", "-c", "source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; " + cmd], cwd=d).returncode


def logs(d):
    return sorted(f for f in os.listdir(d) if re.fullmatch(r"log\.simpleFoam\.\d+", f))


def run(name):
    d = os.path.join(CASES, name)
    if os.path.exists(os.path.join(d, "run.json")): return json.load(open(os.path.join(d, "run.json")))
    if not os.path.exists(os.path.join(d, "constant", "polyMesh", "owner")):
        write_case(name, d)
        if sh("blockMesh > log.blockMesh 2>&1", d): raise SystemExit("mesh failed")
    while True:
        L = logs(d)
        if L and "SIMPLE solution converged" in open(os.path.join(d, L[-1])).read(): break
        k = len(L) + 1
        sh(f"simpleFoam > log.simpleFoam.{k:02d} 2>&1", d)
        t = open(os.path.join(d, f"log.simpleFoam.{k:02d}")).read()
        if "End" not in t and "SIMPLE solution converged" not in t: raise SystemExit(f"simpleFoam stopped early in {d}")
        if k > 40: raise SystemExit("too many segments")
    cpu = 0.0
    for f in logs(d):
        e = re.findall(r"ExecutionTime = ([0-9.e+-]+) s", open(os.path.join(d, f)).read()); cpu += float(e[-1]) if e else 0.0
    t = open(os.path.join(d, logs(d)[-1])).read()
    its = int(re.findall(r"^Time = (\d+)$", t, flags=re.M)[-1])
    zero = sum(len(re.findall(r"No Iterations 0\b", open(os.path.join(d, f)).read())) for f in logs(d))
    re_, n = parse(name)
    r = dict(name=name, Re=re_, n=n, cells=n * n, iterations=its, cpu_s=round(cpu, 2), zero_iteration_solves=zero)
    json.dump(r, open(os.path.join(d, "run.json"), "w"), indent=1)
    return r


def read_U(path, ncell):
    s = open(path).read()
    m = re.search(r"internalField\s+nonuniform\s+List<vector>\s*\n?(\d+)\s*\(", s)
    vals = re.findall(r"\(([-0-9.e+]+) ([-0-9.e+]+) ([-0-9.e+]+)\)", s[m.end():])[:ncell]
    return np.array([[float(a), float(b)] for a, b, _ in vals])


def latest(d):
    return max((x for x in os.listdir(d) if re.fullmatch(r"\d+", x) and x != "0"), key=int)


def field(name):
    """cell-centre grid (n x n) of u and v, index [j (y), i (x)]."""
    d = os.path.join(CASES, name); re_, n = parse(name)
    if os.path.exists(os.path.join(d, "field.npz")) and not any(re.fullmatch(r"\d+", x) and x != "0" for x in os.listdir(d)):
        z = np.load(os.path.join(d, "field.npz")); return z["xc"], z["u"], z["v"]       # the download ships field.npz only
    U = read_U(os.path.join(d, latest(d), "U"), n * n)
    xc = (np.arange(n) + 0.5) / n
    return xc, U[:, 0].reshape(n, n), U[:, 1].reshape(n, n)


def interp(name_or_field, x, y):
    """bilinear interpolation of (u, v) at points x, y, with the wall values (lid u = 1) as the outer ring."""
    from scipy.interpolate import RegularGridInterpolator
    xc, u, v = field(name_or_field) if isinstance(name_or_field, str) else name_or_field
    g = np.concatenate([[0.0], xc, [1.0]])
    U = np.zeros((len(g), len(g))); Vv = np.zeros_like(U)
    U[1:-1, 1:-1], Vv[1:-1, 1:-1] = u, v; U[-1, :] = 1.0; U[-1, 0] = U[-1, -1] = 0.5   # corners: mean of lid and wall
    fu = RegularGridInterpolator((g, g), U); fv = RegularGridInterpolator((g, g), Vv)
    P = np.column_stack([y, x])
    return fu(P), fv(P)


def centreline_u(name, y):
    return interp(name, 0.5 * np.ones_like(y), y)[0]


def post(name):
    d = os.path.join(CASES, name); r = run(name)
    xc, u, v = field(name)
    np.savez_compressed(os.path.join(d, "field.npz"), xc=xc, u=u, v=v)
    gy = np.array([p[0] for p in GHIA100_U]); gu = np.array([p[1] for p in GHIA100_U])
    uc = centreline_u(name, gy)
    inner = (gy > 0) & (gy < 1)
    ys = np.linspace(0.02, 0.98, 961); prof = centreline_u(name, ys); k = int(np.argmin(prof))
    r.update(ghia_rms=float(np.sqrt(np.mean((uc[inner] - gu[inner]) ** 2))), ghia_max=float(np.max(np.abs(uc[inner] - gu[inner]))),
             umin=float(prof[k]), umin_at=float(ys[k]), u_ghia_pts=[float(a) for a in uc])
    json.dump(r, open(os.path.join(d, "post.json"), "w"), indent=1)
    return r


# ---------- conventional inverse: find Re from sparse noisy data -------------------------------------------------------
def invdata(seed=7, ndata=25, noise=0.01, ref="re100_n128"):
    rng = np.random.default_rng(seed)
    x = rng.uniform(0.05, 0.95, ndata); y = rng.uniform(0.05, 0.95, ndata)
    u, v = interp(ref, x, y)
    return dict(x=x.tolist(), y=y.tolist(), u=(u + rng.normal(0, noise, ndata)).tolist(), v=(v + rng.normal(0, noise, ndata)).tolist(),
                noise=noise, ndata=ndata, seed=seed, ref=ref)


def invsearch(n=64, noisefree=False):
    """the search of the paper (n = 64, noisy readings) and two checks: noise-free readings with n = 64 (what the mesh
    alone costs) and the noisy readings with n = 128, the data's own mesh (what the noise alone costs)"""
    from scipy.optimize import minimize_scalar
    out = os.path.join(HERE, "runs", "inv_cav_foam.json" if (n == 64 and not noisefree) else f"inv_cav_foam_n{n}{'_nf' if noisefree else ''}.json")
    D = invdata()
    if n == 64 and not noisefree: json.dump(D, open(os.path.join(HERE, "runs", "inv_cav_data.json"), "w"), indent=1)
    x, y, u, v = (np.array(D[k]) for k in ("x", "y", "u", "v"))
    if noisefree: u, v = interp(D["ref"], x, y)
    evals = []
    def f(lre):
        re_ = round(math.exp(lre), 4); name = f"re{re_:g}_n{n}"
        r = run(name); uu, vv = interp(name, x, y)
        J = float(np.sum((uu - u) ** 2 + (vv - v) ** 2)); evals.append(dict(Re=re_, J=J, cpu_s=r["cpu_s"], iterations=r["iterations"]))
        return J
    res = minimize_scalar(f, bounds=(math.log(50.0), math.log(200.0)), method="bounded", options=dict(xatol=2e-3))
    re_est = math.exp(res.x)
    json.dump(dict(Re_true=100.0, Re_est=re_est, err_pct=100 * (re_est / 100 - 1), n=n, noisefree=noisefree, evals=evals, nsolves=len(evals),
                   cpu_s=sum(e["cpu_s"] for e in evals)), open(out, "w"), indent=1)


if __name__ == "__main__":
    cmd, names = sys.argv[1], sys.argv[2:]
    if cmd == "invsearch":
        invsearch(int(names[0]) if names else 64, len(names) > 1 and names[1] == "nf"); sys.exit()
    for nm in names:
        r = run(nm) if cmd == "run" else post(nm)
        print(json.dumps({k: r[k] for k in r if k != "u_ghia_pts"}), flush=True)
