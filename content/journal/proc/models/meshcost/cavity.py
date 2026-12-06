"""Lid-driven cavity at Re = 1000 on mesh families for the accuracy-per-hour study (Chmltech Online Journal, Vol. 106, Issue 31).

OpenFOAM v1912 simpleFoam, laminar, steady, the same set-up as CFD series Part 3 (content/cfd/part3/run_cases.py) but in
three families so the cost of accuracy can be compared:
  lu<N> : uniform N x N, second-order bounded linearUpwind convection (Part 3's scheme)
  up<N> : uniform N x N, first-order upwind convection
  gw<N> : N x N packed toward the walls (each half grows 4x toward the middle), linearUpwind
Runs are resumable: simpleFoam writes every 2,000 iterations and restarts from the latest time; solver CPU time is the
sum over segments of each log's last ExecutionTime (one core). The stopping rule is Part 3's: initial residuals below
1e-8 (p) and 1e-9 (U).

Usage:  python3 cavity.py run <name> [<name> ...]      (needs: source /usr/share/openfoam/etc/bashrc)
        python3 cavity.py post <name> [...]            (centreline extrema and errors against Botella & Peyret 1998)
        python3 cavity.py write <name> <dir>           (case files only, for the desktop package)
"""
import json, math, os, re, shutil, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(HERE, "cases")
NU = 0.001
GRADE_W = "((0.5 0.5 4) (0.5 0.5 0.25))"
# Botella & Peyret (1998), Comput. Fluids 27(4), 421-433, as tabulated by Marchi et al. (2009) and used in Part 3
REF = {"umin": (-0.3885698, 0.1717), "vmax": (0.3769447, 0.1578), "vmin": (-0.5270771, 0.9092)}
H = "FoamFile { version 2.0; format ascii; class %s; object %s; }\n"


def parse(name):
    m = re.fullmatch(r"(lu|up|gw)(\d+)", name)
    if not m: raise SystemExit(f"bad case name {name}")
    fam, n = m.group(1), int(m.group(2))
    return dict(family=fam, n=n, grading=GRADE_W if fam == "gw" else "1",
                scheme="bounded Gauss upwind" if fam == "up" else "bounded Gauss linearUpwind grad(U)")


def write_case(name, d):
    s = parse(name); n, g = s["n"], s["grading"]
    shutil.rmtree(d, ignore_errors=True)
    for x in ("0", "constant", "system"): os.makedirs(os.path.join(d, x))
    W = lambda p, t: open(os.path.join(d, p), "w").write(t)
    W("system/blockMeshDict", H % ("dictionary", "blockMeshDict") + f"""convertToMeters 1;
vertices ((0 0 0)(1 0 0)(1 1 0)(0 1 0)(0 0 0.01)(1 0 0.01)(1 1 0.01)(0 1 0.01));
blocks (hex (0 1 2 3 4 5 6 7) ({n} {n} 1) simpleGrading ({g} {g} 1));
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
divSchemes { default none; div(phi,U) %s; div((nuEff*dev2(T(grad(U))))) Gauss linear; }
laplacianSchemes { default Gauss linear corrected; }
interpolationSchemes { default linear; }
snGradSchemes { default corrected; }
""" % s["scheme"])
    W("system/fvSolution", H % ("dictionary", "fvSolution") + """solvers {
 p { solver GAMG; smoother GaussSeidel; tolerance 1e-10; relTol 0.05; minIter 1; }
 U { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-11; relTol 0.1; minIter 1; } }
SIMPLE { consistent yes; nNonOrthogonalCorrectors 0; pRefCell 0; pRefValue 0;
 residualControl { p 1e-8; U 1e-9; } }
relaxationFactors { equations { U 0.9; } fields { p 1; } }
""")
    W("constant/transportProperties", H % ("dictionary", "transportProperties") + "transportModel Newtonian;\nnu %g;\n" % NU)
    W("constant/turbulenceProperties", H % ("dictionary", "turbulenceProperties") + "simulationType laminar;\n")
    W("0/U", H % ("volVectorField", "U") + """dimensions [0 1 -1 0 0 0 0]; internalField uniform (0 0 0);
boundaryField { movingWall { type fixedValue; value uniform (1 0 0); } fixedWalls { type noSlip; } frontAndBack { type empty; } }
""")
    W("0/p", H % ("volScalarField", "p") + """dimensions [0 2 -2 0 0 0 0]; internalField uniform 0;
boundaryField { movingWall { type zeroGradient; } fixedWalls { type zeroGradient; } frontAndBack { type empty; } }
""")
    json.dump(dict(name=name, **s), open(os.path.join(d, "case.json"), "w"), indent=1)


def sh(cmd, d):
    return subprocess.run(["bash", "-c", "source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; " + cmd], cwd=d).returncode


def logs(d):
    return sorted(f for f in os.listdir(d) if re.fullmatch(r"log\.simpleFoam\.\d+", f))   # finished cases keep them gzipped (.gz)


def run(name, d=None):
    d = d or os.path.join(CASES, name)
    if os.path.exists(os.path.join(d, "run.json")): return json.load(open(os.path.join(d, "run.json")))
    if not os.path.exists(os.path.join(d, "constant", "polyMesh", "owner")):
        write_case(name, d)
        if sh("blockMesh > log.blockMesh 2>&1 && checkMesh > log.checkMesh 2>&1", d): raise SystemExit("mesh failed")
    while True:
        L = logs(d)
        if L and "SIMPLE solution converged" in open(os.path.join(d, L[-1])).read(): break
        k = len(L) + 1
        t0 = time.time()
        sh(f"simpleFoam > log.simpleFoam.{k:02d} 2>&1", d)
        if "End" not in open(os.path.join(d, f"log.simpleFoam.{k:02d}")).read() and \
           "SIMPLE solution converged" not in open(os.path.join(d, f"log.simpleFoam.{k:02d}")).read():
            raise SystemExit(f"simpleFoam stopped early in {d}, see log.simpleFoam.{k:02d}")
        if k > 40: raise SystemExit("too many segments")
    cpu, wall_its = 0.0, 0
    for f in logs(d):
        t = open(os.path.join(d, f)).read()
        e = re.findall(r"ExecutionTime = ([0-9.e+-]+) s", t)
        cpu += float(e[-1]) if e else 0.0
    t = open(os.path.join(d, logs(d)[-1])).read()
    its = int(re.findall(r"^Time = (\d+)$", t, flags=re.M)[-1])
    ck = open(os.path.join(d, "log.checkMesh")).read()
    cells = int(re.search(r"cells:\s+(\d+)", ck).group(1))
    zero = sum(len(re.findall(r"No Iterations 0\b", open(os.path.join(d, f)).read())) for f in logs(d))
    r = dict(name=name, cells=cells, iterations=its, cpu_s=round(cpu, 2), segments=len(logs(d)), zero_iteration_solves=zero,
             converged=True, **parse(name))
    json.dump(r, open(os.path.join(d, "run.json"), "w"), indent=1)
    return r


# ---------- post-processing (reads the binary fields with foamToVTK-free parsing via foamFormatConvert to ascii) ----------
def read_vectors(path):
    s = open(path, "rb").read()
    m = re.search(rb"internalField\s+nonuniform\s+List<vector>\s*\n?(\d+)\s*\(", s)
    if m:
        n = int(m.group(1)); body = s[m.end():]
    else:
        m = re.search(rb"\n(\d+)\s*\n\(", s); n = int(m.group(1)); body = s[m.end():]
    import struct
    if b"format      binary" in s[:600] or b"format binary" in s[:600]:
        return [struct.unpack_from("<3d", body, 24 * i) for i in range(n)]
    vals = re.findall(rb"\(([-0-9.e+]+) ([-0-9.e+]+) ([-0-9.e+]+)\)", body)[:n]
    return [(float(a), float(b), float(c)) for a, b, c in vals]


def latest(d):
    return max((x for x in os.listdir(d) if re.fullmatch(r"\d+", x) and x != "0"), key=int)


def load(d):
    pts = read_vectors(os.path.join(d, "constant", "polyMesh", "points"))
    xs = sorted({round(p[0], 12) for p in pts}); ys = sorted({round(p[1], 12) for p in pts})
    U = read_vectors(os.path.join(d, latest(d), "U"))
    nx, ny = len(xs) - 1, len(ys) - 1
    assert len(U) == nx * ny, (len(U), nx, ny)
    xc = [(xs[i] + xs[i + 1]) / 2 for i in range(nx)]; yc = [(ys[j] + ys[j + 1]) / 2 for j in range(ny)]
    return dict(xs=xs, ys=ys, xc=xc, yc=yc, U=U, nx=nx, ny=ny)


def centre(c, along):
    nx, ny, U = c["nx"], c["ny"], c["U"]
    if along == "y":
        k = max(i for i in range(nx) if c["xc"][i] < 0.5); a, b = c["xc"][k], c["xc"][k + 1]; w = (0.5 - a) / (b - a)
        return c["yc"], [U[j * nx + k][0] * (1 - w) + U[j * nx + k + 1][0] * w for j in range(ny)]
    k = max(j for j in range(ny) if c["yc"][j] < 0.5); a, b = c["yc"][k], c["yc"][k + 1]; w = (0.5 - a) / (b - a)
    return c["xc"], [U[k * nx + i][1] * (1 - w) + U[(k + 1) * nx + i][1] * w for i in range(nx)]


def extremum(s, f, kind):
    i = (min if kind == "min" else max)(range(len(f)), key=lambda k: f[k])
    i = min(max(i, 1), len(f) - 2)
    (x0, x1, x2), (y0, y1, y2) = s[i - 1:i + 2], f[i - 1:i + 2]
    dd = (x0 - x1) * (x0 - x2) * (x1 - x2)
    A = (x2 * (y1 - y0) + x1 * (y0 - y2) + x0 * (y2 - y1)) / dd
    B = (x2 * x2 * (y0 - y1) + x1 * x1 * (y2 - y0) + x0 * x0 * (y1 - y2)) / dd
    C = (x1 * x2 * (x1 - x2) * y0 + x2 * x0 * (x2 - x0) * y1 + x0 * x1 * (x0 - x1) * y2) / dd
    xv = -B / (2 * A)
    return A * xv * xv + B * xv + C, xv


def post(name, d=None):
    d = d or os.path.join(CASES, name)
    c = load(d)
    ys, u = centre(c, "y"); xs, v = centre(c, "x")
    umin, uat = extremum(ys, u, "min"); vmax, vat = extremum(xs, v, "max"); vmin, vnat = extremum(xs, v, "min")
    vals = dict(umin=umin, vmax=vmax, vmin=vmin)
    err = {k: (vals[k] - REF[k][0]) / abs(REF[k][0]) * (1 if REF[k][0] > 0 else -1) for k in vals}
    # err > 0 means the vortex is too weak (|value| below the reference)
    err = {k: (abs(REF[k][0]) - abs(vals[k])) / abs(REF[k][0]) for k in vals}
    r = json.load(open(os.path.join(d, "run.json")))
    r.update(umin=umin, umin_at=uat, vmax=vmax, vmax_at=vat, vmin=vmin, vmin_at=vnat, err_weak=err,
             dx_min=min(b - a for a, b in zip(c["xs"], c["xs"][1:])))
    json.dump(r, open(os.path.join(d, "post.json"), "w"), indent=1)
    return r


if __name__ == "__main__":
    cmd, names = sys.argv[1], sys.argv[2:]
    if cmd == "write":
        write_case(names[0], names[1]); print(names[1])
    for nm in (names if cmd in ("run", "post") else []):
        r = run(nm) if cmd == "run" else post(nm)
        print(json.dumps({k: r[k] for k in r if k not in ("scheme",)}), flush=True)
