"""CFD series Part 3: lid-driven cavity at Re = 1000 on a family of meshes (OpenFOAM v1912, simpleFoam, laminar).

Writes one case per mesh under content/cfd/part3/cases/<name>, runs blockMesh and simpleFoam (serial),
records cells, iterations, solver CPU time (ExecutionTime; used in the article), wall-clock time (not used: the machine is shared) and final residuals in content/cfd/part3/runs.json.

Usage:  bash -c "source /usr/share/openfoam/etc/bashrc && python3 content/cfd/part3/run_cases.py [names...]"
"""
import json, os, re, shutil, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(HERE, "cases")
NU = 0.001          # m2/s; lid speed 1 m/s, side 1 m  ->  Re = 1000

# name: (cells per side, grading x/y as an OpenFOAM simpleGrading entry, label)
MESHES = {
    "u20":  (20,  "1", "Uniform 20 × 20"),
    "u40":  (40,  "1", "Uniform 40 × 40"),
    "u80":  (80,  "1", "Uniform 80 × 80"),
    "u160": (160, "1", "Uniform 160 × 160"),
    # 40 x 40 with cells packed toward the walls (each half grows 4x toward the middle)
    "g40w": (40,  "((0.5 0.5 4) (0.5 0.5 0.25))", "40 × 40, fine at the walls"),
    # 40 x 40 with cells packed toward the middle (each half shrinks 4x toward the middle): the wrong place
    "g40c": (40,  "((0.5 0.5 0.25) (0.5 0.5 4))", "40 × 40, fine in the middle"),
}
H = "FoamFile { version 2.0; format ascii; class %s; object %s; }\n"


def write_case(name):
    n, g, _ = MESHES[name]
    d = os.path.join(CASES, name)
    shutil.rmtree(d, ignore_errors=True)
    for s in ("0", "constant", "system"): os.makedirs(os.path.join(d, s))
    W = lambda p, s: open(os.path.join(d, p), "w").write(s)
    W("system/blockMeshDict", H % ("dictionary", "blockMeshDict") + f"""convertToMeters 1;
vertices ((0 0 0)(1 0 0)(1 1 0)(0 1 0)(0 0 0.01)(1 0 0.01)(1 1 0.01)(0 1 0.01));
blocks (hex (0 1 2 3 4 5 6 7) ({n} {n} 1) simpleGrading ({g} {g} 1));
boundary (
 movingWall {{ type wall; faces ((3 7 6 2)); }}
 fixedWalls {{ type wall; faces ((0 4 7 3)(2 6 5 1)(1 5 4 0)); }}
 frontAndBack {{ type empty; faces ((0 3 2 1)(4 5 6 7)); }}
);
""")
    W("system/controlDict", H % ("dictionary", "controlDict") + """application simpleFoam; startFrom startTime; startTime 0;
stopAt endTime; endTime 40000; deltaT 1; writeControl timeStep; writeInterval 40000; purgeWrite 1;
writeFormat ascii; writePrecision 10; writeCompression off; timeFormat general; timePrecision 8; runTimeModifiable false;
""")
    W("system/fvSchemes", H % ("dictionary", "fvSchemes") + """ddtSchemes { default steadyState; }
gradSchemes { default Gauss linear; }
divSchemes { default none; div(phi,U) bounded Gauss linearUpwind grad(U); div((nuEff*dev2(T(grad(U))))) Gauss linear; }
laplacianSchemes { default Gauss linear corrected; }
interpolationSchemes { default linear; }
snGradSchemes { default corrected; }
""")
    W("system/fvSolution", H % ("dictionary", "fvSolution") + """solvers {
 p { solver GAMG; smoother GaussSeidel; tolerance 1e-10; relTol 0.05; }
 U { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-11; relTol 0.1; } }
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
    return d


def run(name):
    d = write_case(name)
    subprocess.run("blockMesh > log.blockMesh 2>&1 && checkMesh > log.checkMesh 2>&1", shell=True, cwd=d, check=True)
    t0 = time.time()
    subprocess.run("simpleFoam > log.simpleFoam 2>&1", shell=True, cwd=d, check=True)
    wall = time.time() - t0
    log = open(os.path.join(d, "log.simpleFoam")).read()
    its = re.findall(r"^Time = (\d+)$", log, flags=re.M)
    ru = re.findall(r"Solving for Ux, Initial residual = ([0-9.e+-]+)", log)
    rp = re.findall(r"Solving for p, Initial residual = ([0-9.e+-]+)", log)
    conv = "SIMPLE solution converged" in log
    cpu = float(re.findall(r"ExecutionTime = ([0-9.e+-]+) s", log)[-1])     # solver CPU time, one core
    ck = open(os.path.join(d, "log.checkMesh")).read()
    q = {}
    for k, pat in (("nonOrth", r"Mesh non-orthogonality Max: ([0-9.e+-]+)"), ("skew", r"Max skewness = ([0-9.e+-]+)"),
                   ("aspect", r"Max aspect ratio = ([0-9.e+-]+)")):
        m = re.search(pat, ck); q[k] = float(m.group(1)) if m else None
    cells = int(re.search(r"cells:\s+(\d+)", ck).group(1))
    return dict(name=name, label=MESHES[name][2], n=MESHES[name][0], cells=cells, iterations=int(its[-1]), cpu_s=cpu, wall_s=round(wall, 2),
                converged=conv, res_Ux=float(ru[-1]), res_p=float(rp[-1]), quality=q)


if __name__ == "__main__":
    names = sys.argv[1:] or list(MESHES)
    out = os.path.join(HERE, "runs.json")
    runs = json.load(open(out)) if os.path.exists(out) else {}
    for nm in names:
        r = run(nm); runs[nm] = r
        print(json.dumps(r)); sys.stdout.flush()
        json.dump(runs, open(out, "w"), indent=1)
