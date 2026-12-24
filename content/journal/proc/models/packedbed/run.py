"""Build, solve and post-process one axisymmetric vessel case with porousSimpleFoam (OpenFOAM v1912).
Usage: python3 run.py name key=value ...   keys: dn dp eps L hs baffle lev U0 visc rho"""
import json, math, os, re, shutil, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bed as B, foamio as F
H = "FoamFile {{ version 2.0; format ascii; class {c}; object {o}; }}\n"
def w(case, rel, t, c="dictionary"):
    p = os.path.join(case, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(H.format(c=c, o=os.path.basename(rel)) + t)

def mesh(o):
    """z = 0 at the bed top, positive down (flow direction = +x of the wedge). Rectangles x[i],r[j] on a 5 deg wedge."""
    rn = o["dn"] / 2; f = o["lev"]; R = B.R; hs, L = o["hs"], o["L"]
    pipe = 4 * o["dn"]
    xs = [-hs - pipe, -hs, 0, min(0.5, L / 2), L, L + hs, L + hs + pipe]; rs = [0, rn, R]
    bz = None
    if o["baffle"]:
        zb = -hs + 0.5 * o["dn"]; xs = sorted(set(xs + [zb, zb + 0.01])); rb = o["baffle"] / 2; rs = sorted(set(rs + [rb])); bz = (zb, rb)
    h0 = min(0.0075, rn / 5) / f; hb = 0.0125 / f
    nr = [max(2, round((rs[j + 1] - rs[j]) / (h0 if j == 0 else hb))) for j in range(len(rs) - 1)]
    t = math.radians(2.5); c, s = math.cos(t), math.sin(t); V = []; vid = {}
    def v(i, j, k):
        key = (i, j, 0 if j == 0 else k)
        if key not in vid: vid[key] = len(V); r = rs[j]; V.append((xs[i], r * c, 0 if j == 0 else (r * s if k else -r * s)))
        return vid[key]
    blocks, solid = [], set()
    def inside(i, j):
        xm = (xs[i] + xs[i + 1]) / 2; rm = (rs[j] + rs[j + 1]) / 2
        if (xm < -hs or xm > L + hs) and rm > rn: return False
        if bz and bz[0] < xm < bz[0] + .01 and rm < bz[1]: return False
        return True
    P = dict(inlet=[], outlet=[], walls=[], front=[], back=[])
    ncell = 0
    for i in range(len(xs) - 1):
        dx = xs[i + 1] - xs[i]; xm = (xs[i] + xs[i + 1]) / 2
        g = 1
        if xm < -hs or xm > L + hs: n = max(4, round(dx / (2.5 * h0)))
        elif 0 < xm < 0.5 + 1e-9 and xs[i] == 0: n = round(dx / (0.0075 / f)); g = 4; 
        elif 0 < xm < L: n = max(6, round(dx / (0.03 / f)))
        else: n = max(1 if dx < .02 else 4, round(dx / (0.0075 / f)))
        for j in range(len(rs) - 1):
            if not inside(i, j): continue
            q = [v(i, j, 0), v(i + 1, j, 0), v(i + 1, j + 1, 0), v(i, j + 1, 0), v(i, j, 1), v(i + 1, j, 1), v(i + 1, j + 1, 1), v(i, j + 1, 1)]
            zone = "bed" if 0 < xm < L else ""
            blocks.append(f"hex ({' '.join(map(str, q))}) {zone} ({n} {nr[j]} 1) simpleGrading ({g} 1 1)"); ncell += n * nr[j]
            P["back"].append((q[0], q[1], q[2], q[3])); P["front"].append((q[4], q[5], q[6], q[7]))
            if i == 0: P["inlet"].append((q[0], q[4], q[7], q[3]))
            elif not inside(i - 1, j): P["walls"].append((q[0], q[4], q[7], q[3]))
            if i == len(xs) - 2: P["outlet"].append((q[1], q[2], q[6], q[5]))
            elif not inside(i + 1, j): P["walls"].append((q[1], q[2], q[6], q[5]))
            if j == len(rs) - 2 or not inside(i, j + 1): P["walls"].append((q[3], q[7], q[6], q[2]))
            if j > 0 and not inside(i, j - 1): P["walls"].append((q[0], q[1], q[5], q[4]))
    ty = dict(inlet="patch", outlet="patch", walls="wall", front="wedge", back="wedge")
    bd = "\n".join(f"{p} {{ type {ty[p]}; faces ({' '.join('(' + ' '.join(map(str, q)) + ')' for q in fs)}); }}" for p, fs in P.items())
    return ("scale 1;\nvertices (\n" + "\n".join("(%.9g %.9g %.9g)" % x for x in V) + "\n);\nblocks (\n" + "\n".join(blocks) +
            f"\n);\nedges ();\nboundary (\n{bd}\n);\n"), ncell

def build(name, **k):
    o = dict(dn=0.10, dp=B.DP, eps=B.EPS, L=B.L, hs=B.HS, baffle=0, lev=1.0, U0=B.U0, visc=B.MU, rho=B.RHO, it=3000, prof=0); o.update(k)
    case = os.path.join(HERE, "cases", name); shutil.rmtree(case, ignore_errors=True)
    m, nc = mesh(o); w(case, "system/blockMeshDict", m); nu = o["visc"] / o["rho"]
    Un = o["U0"] * (B.D / o["dn"]) ** 2; kk = 1.5 * (0.05 * Un) ** 2; om = kk ** .5 / (0.09 ** .25 * 0.07 * o["dn"])
    def fld(n, dim, val, inl, out, wal, cls="volScalarField"):
        w(case, "0/" + n, f"dimensions {dim}; internalField uniform {val};\nboundaryField {{ inlet {{ {inl} }} outlet {{ {out} }} walls {{ {wal} }} front {{ type wedge; }} back {{ type wedge; }} }}\n", cls)
    io = lambda x: f"type inletOutlet; inletValue uniform {x}; value uniform {x};"
    fld("U", "[0 1 -1 0 0 0 0]", f"({o['U0']} 0 0)", f"type fixedValue; value uniform ({Un} 0 0);", io("(0 0 0)"), "type noSlip;", "volVectorField")
    fld("p", "[0 2 -2 0 0 0 0]", 0, "type zeroGradient;", "type fixedValue; value uniform 0;", "type zeroGradient;")
    fld("k", "[0 2 -2 0 0 0 0]", kk * .01, f"type fixedValue; value uniform {kk};", io(kk), f"type kqRWallFunction; value uniform {kk};")
    fld("omega", "[0 0 -1 0 0 0 0]", om, f"type fixedValue; value uniform {om};", io(om), f"type omegaWallFunction; value uniform {om};")
    fld("nut", "[0 2 -1 0 0 0 0]", 0, "type calculated; value uniform 0;", "type calculated; value uniform 0;", "type nutkWallFunction; value uniform 0;")
    d, f = B.DF(o["dp"], o["eps"])
    w(case, "constant/transportProperties", f"transportModel Newtonian; nu {nu};\n")
    w(case, "constant/turbulenceProperties", "simulationType RAS; RAS { RASModel kOmegaSST; turbulence on; printCoeffs off; }\n")
    w(case, "constant/porosityProperties", f"bed {{ type DarcyForchheimer; active yes; cellZone bed; d ({d} {d} {d}); f ({f} {f} {f}); coordinateSystem {{ origin (0 0 0); e1 (1 0 0); e2 (0 1 0); }} }}\n")
    w(case, "system/controlDict", f"application porousSimpleFoam; startFrom latestTime; startTime 0; stopAt endTime; endTime {o['it']}; deltaT 1; writeControl timeStep; writeInterval 500; purgeWrite 2; writeFormat ascii; writePrecision 10; timeFormat general; runTimeModifiable false;\n")
    w(case, "system/fvSchemes", "ddtSchemes { default steadyState; } gradSchemes { default Gauss linear; grad(U) cellLimited Gauss linear 1; } divSchemes { default none; div(phi,U) bounded Gauss linearUpwind grad(U); div(phi,k) bounded Gauss limitedLinear 1; div(phi,omega) bounded Gauss limitedLinear 1; div((nuEff*dev2(T(grad(U))))) Gauss linear; } laplacianSchemes { default Gauss linear corrected; } interpolationSchemes { default linear; } snGradSchemes { default corrected; } wallDist { method meshWave; }\n")
    w(case, "system/fvSolution", 'solvers { p { solver GAMG; smoother GaussSeidel; tolerance 1e-10; relTol 0.01; minIter 1; } "(U|k|omega)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-12; relTol 0.1; minIter 1; } }\nSIMPLE { nUCorrectors 2; nNonOrthogonalCorrectors 0; consistent no; residualControl { } }\nrelaxationFactors { fields { p 0.3; } equations { U 0.7; k 0.5; omega 0.5; } }\n')
    o.update(cells=nc, Un=Un, name=name); json.dump(o, open(os.path.join(case, "case.json"), "w"), indent=1); return case

def sh(case, cmd, log):
    e = subprocess.run(["bash", "-c", f"source /usr/share/openfoam/etc/bashrc 2>/dev/null; {cmd} > {log} 2>&1"], cwd=case); return e.returncode

def profile(case):
    """prof=1: replace the flat inlet profile by a 1/7-power (developed turbulent pipe) profile of the same flow, once the mesh exists."""
    o = json.load(open(os.path.join(case, "case.json"))); m = F.Mesh(case); b = open(os.path.join(case, "constant/polyMesh/boundary")).read(); q = re.search(r"inlet\s*\{[^}]*?nFaces\s+(\d+);\s*startFace\s+(\d+);", b); n, s = int(q[1]), int(q[2])
    r = np.hypot(m.Cf[s:s + n, 1], m.Cf[s:s + n, 2]); A = m.magSf[s:s + n]; u = (1 - np.minimum(r / (o["dn"] / 2), .9999)) ** (1 / 7); u *= o["Un"] * A.sum() / (u * A).sum()
    p = os.path.join(case, "0/U"); t = open(p).read(); L = "nonuniform List<vector> %d (%s)" % (n, " ".join(f"({x:.8g} 0 0)" for x in u)); open(p, "w").write(re.sub(r"(inlet \{ type fixedValue; value )uniform \([^)]*\)", lambda k: k[1] + L, t))

def post(case):
    o = json.load(open(os.path.join(case, "case.json"))); ts = sorted((d for d in os.listdir(case) if re.fullmatch(r"\d+", d)), key=int)
    m = F.Mesh(case); x, r = m.C[:, 0], np.hypot(m.C[:, 1], m.C[:, 2]); out = dict(o); L = o["L"]
    ax = np.where(np.abs(m.Sf[:m.nint, 0]) > .999 * m.magSf[:m.nint])[0]; xf, rf = m.Cf[ax, 0], np.hypot(m.Cf[ax, 1], m.Cf[ax, 2]); XF = np.unique(np.round(xf[(xf > -1e-9) & (xf < L - 1e-9)], 9))
    def prof(t):
        """Superficial velocity from the solved face fluxes phi (conservative), at every mesh plane from the bed top down."""
        s = F._body(os.path.join(case, t, "phi")); n, st = F._list_start(s); phi = np.array(s[st:s.index(")", st)].split(), float)
        p, _ = F.read_field(case, t, "p", m); P = []
        for xi in XF:
            j = np.where(np.abs(xf - xi) < 1e-6)[0]; j = j[np.argsort(rf[j])]; fa = ax[j]; A = m.magSf[fa]; u = phi[fa] * np.sign(m.Sf[fa, 0]) / A; um = (u * A).sum() / A.sum()
            down = np.where(x[m.owner[fa]] > x[m.neigh[fa]], m.owner[fa], m.neigh[fa]); i = down; r_ = rf[j]
            pm = (p[i] * A).sum() / A.sum() * o["rho"]
            P.append((float(xi), float(np.sqrt((((u - um) ** 2) * A).sum() / A.sum()) / um), float(u.max() / um), float(u.min() / um), float(um), float(pm), float((p[i] * o["rho"]).max() - pm), float((p[i] * o["rho"]).min() - pm), r_.tolist(), (u / um).tolist(), float((x[i] * A).sum() / A.sum())))
        return P
    P = prof(ts[-1]); Q = prof(ts[-2]) if len(ts) > 1 and ts[-2] != "0" else P
    out["x"] = [a[0] for a in P]; out["cov"] = [a[1] for a in P]; out["umax"] = [a[2] for a in P]; out["umin"] = [a[3] for a in P]; out["pbar"] = [a[5] for a in P]
    out["dpmax"] = P[0][6]; out["dpmin"] = P[0][7]; out["um"] = P[0][4]
    out["r"] = P[0][8]; out["u_top"] = P[0][9]; out["cov_prev"] = Q[0][1]
    a, b, g = B.ergun(o["U0"], o["dp"], o["eps"], o["rho"], o["visc"]); out["ergun"] = g; out["q_jet"] = .5 * o["rho"] * o["Un"] ** 2
    mid = [(a[10], a[5]) for a in P if L * .4 < a[0] < L * .9]; s = np.polyfit(*zip(*mid), 1)[0]; out["dpdz_deep"] = -float(s)
    lam = B.J11 / B.R * math.sqrt((a + 2 * b * o["U0"]) / (a + b * o["U0"])); out["lam_theory"] = lam
    c = np.array(out["cov"]); X = np.array(out["x"]); sel = (c < .03 * c[0]) & (c > .003 * c[0]) & (X < L * .5); out['z1'] = float(np.interp(-.01, -c[X < L * .5], X[X < L * .5])) if c[0] > .01 else 0.0; out['lead'] = float(np.trapezoid(1 - 1 / np.array(out['umax']), X));  # front speed ~ u, so its lead is the integral of (1 - U/u)
    out["lam_cfd"] = float(-np.polyfit(X[sel], np.log(c[sel]), 1)[0]) if sel.sum() > 3 else None
    lg = open(os.path.join(case, "log.solve")).read(); res = {}
    for f in ("Ux", "Uy", "p", "k", "omega"):
        v = re.findall(rf"Solving for {f}, Initial residual = ([\d.e+-]+)", lg); res[f] = float(v[-1]) if v else None
    out["res"] = res; out["skipped"] = len(re.findall("No Iterations 0", lg)); out["cpu"] = float(re.findall(r"ExecutionTime = ([\d.]+)", lg)[-1]); out["iters"] = int(ts[-1])
    json.dump(out, open(os.path.join(case, "post.json"), "w")); return out

if __name__ == "__main__":
    if sys.argv[2:] == ["post"]: o = post(os.path.join(HERE, "cases", sys.argv[1])); print(o["um"], o["cov"][:4], o["cov_prev"], o["umax"][0], o["umin"][0], o["lam_cfd"], o["lam_theory"]); sys.exit()
    kw = {k: float(v) for k, v in (a.split("=") for a in sys.argv[2:])}
    if "it" in kw: kw["it"] = int(kw["it"])
    c = build(sys.argv[1], **kw); a = sh(c, "blockMesh", "log.mesh")
    if kw.get("prof"): profile(c)
    print(a, sh(c, "porousSimpleFoam", "log.solve"))
    o = post(c); print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in o.items() if k not in ("x", "cov", "umax", "umin", "pbar", "r", "u_top")}); print("cov top", o["cov"][:3], o["umax"][0], o["umin"][0])
