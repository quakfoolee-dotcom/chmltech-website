"""CFD series Part 5: OpenFOAM cases for the trust checks (straight pipe, laminar and turbulent, and a 90-degree bend).

Writes OpenFOAM v1912 cases under content/cfd/part5/run/<name>/ and runs them serially.

Usage:  python3 content/cfd/part5/cases.py straight     # turbulent flows + mesh study + laminar + smooth-wall SST
        python3 content/cfd/part5/cases.py bend
Then:   python3 content/cfd/part5/post.py              # results.json and assets/data/cfd/part5/*.json
"""
import math, os, subprocess, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "content", "articles"))
from sizing_line_article import R15, Q_R                      # 1.5 in. sch 40 bore and rated flow of the equipment sizing series
from sizing_articles import RHO, MU                            # 850 kg/m3, 0.60 mPa.s
RUN = os.path.join(HERE, "run")

D = R15["id"] / 1000.0            # 0.04094 m
R = D / 2
NU = MU / RHO                      # kinematic viscosity, m2/s
EPS = 0.045e-3                     # m, commercial steel (same as the sizing series); used as equivalent sand roughness Ks
MU_LAM = 0.060                     # Pa.s, a 60 mPa.s oil for the laminar check (inside the viscosity what-if of Part 5's figure)
WEDGE = 2.5                        # degrees, half-angle of the axisymmetric wedge (patches at +/-2.5, 5 degrees in total)
FLOWS = [0.50, 0.75, 1.00, 1.25]   # fractions of the rated flow solved for the turbulent straight pipe
NR_STUDY = [12, 18, 27]            # radial cells for the mesh study at the rated flow (ratio 1.5)
NR_BASE = 18
SST_MESHES = [("sst_coarse", 40, 0.05), ("sst_y1", 80, 0.02), ("sst_smooth", 100, 0.004), ("sst_fine", 120, 0.003),
              ("sst_y008", 160, 0.001814), ("sst_y004", 200, 0.001042)]

HDR = "FoamFile { version 2.0; format ascii; class %s; object %s; }\n"


def vel(frac):
    return frac * Q_R / 3600 / (math.pi * D * D / 4)


def w(path, cls, obj, body):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(HDR % (cls, obj) + body)


def sh(case, cmd, log):
    r = subprocess.run(f"source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; cd '{case}' && {cmd} > {log} 2>&1",
                       shell=True, executable="/bin/bash")
    if r.returncode:
        print(open(os.path.join(case, log)).read()[-3000:]); raise SystemExit(f"{cmd} failed in {case}")


# ------------------------------------------------------------------ straight pipe, fully developed (cyclic wedge)
def straight(name, U, nu, model, nr, rough=True, grade=1.0, iters=4000, cs=0.5):
    c = os.path.join(RUN, name)
    Lx, nx = 0.02, 4
    a = math.radians(WEDGE); yc, zs = R * math.cos(a), R * math.sin(a)
    w(f"{c}/system/blockMeshDict", "dictionary", "blockMeshDict", f"""convertToMeters 1;
vertices ((0 0 0) (0 {yc} {-zs}) (0 {yc} {zs}) ({Lx} 0 0) ({Lx} {yc} {-zs}) ({Lx} {yc} {zs}));
blocks (hex (0 3 4 1 0 3 5 2) ({nx} {nr} 1) simpleGrading (1 {grade} 1));
edges (arc 1 2 (0 {R} 0) arc 4 5 ({Lx} {R} 0));
boundary (
 inlet  {{ type cyclic; neighbourPatch outlet; faces ((0 1 2 0)); }}
 outlet {{ type cyclic; neighbourPatch inlet;  faces ((3 5 4 3)); }}
 wall   {{ type wall; faces ((1 4 5 2)); }}
 front  {{ type wedge; faces ((0 3 4 1)); }}
 back   {{ type wedge; faces ((0 2 5 3)); }}
 axis   {{ type empty; faces ((0 3 3 0)); }}
);
""")
    w(f"{c}/system/controlDict", "dictionary", "controlDict", f"""application simpleFoam; startFrom latestTime; stopAt endTime; endTime {iters};
deltaT 1; writeControl timeStep; writeInterval {iters}; purgeWrite 1; writeFormat ascii; writePrecision 8;
timeFormat general; runTimeModifiable false;
""")   # function objects fail in this OpenFOAM build ("sha1" IOstream error), so y+ and wall shear are computed in post.py
    w(f"{c}/system/fvSchemes", "dictionary", "fvSchemes", """ddtSchemes { default steadyState; }
gradSchemes { default Gauss linear; }
divSchemes { default none; div(phi,U) bounded Gauss linearUpwind grad(U); div(phi,k) bounded Gauss upwind;
 div(phi,epsilon) bounded Gauss upwind; div(phi,omega) bounded Gauss upwind; div((nuEff*dev2(T(grad(U))))) Gauss linear; }
laplacianSchemes { default Gauss linear corrected; }
interpolationSchemes { default linear; }
snGradSchemes { default corrected; }
wallDist { method meshWave; }
""")
    w(f"{c}/system/fvSolution", "dictionary", "fvSolution", """solvers {
 p { solver GAMG; smoother GaussSeidel; tolerance 1e-10; relTol 0.01; minIter 1; }
 "(U|k|epsilon|omega)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-12; relTol 0.05; minIter 1; } }
SIMPLE { nNonOrthogonalCorrectors 0; consistent yes; pRefCell 0; pRefValue 0;
 residualControl { p 1e-7; U 1e-8; "(k|epsilon|omega)" 1e-8; } }
relaxationFactors { equations { U 0.9; ".*" 0.7; } }
""")
    w(f"{c}/system/fvOptions", "dictionary", "fvOptions", f"""momentumSource {{ type meanVelocityForce; selectionMode all; fields (U); Ubar ({U} 0 0); relaxation 1.0; }}
""")
    w(f"{c}/constant/transportProperties", "dictionary", "transportProperties", f"transportModel Newtonian; nu {nu};\n")
    if model == "laminar":
        w(f"{c}/constant/turbulenceProperties", "dictionary", "turbulenceProperties", "simulationType laminar;\n")
    else:
        w(f"{c}/constant/turbulenceProperties", "dictionary", "turbulenceProperties",
          f"simulationType RAS; RAS {{ RASModel {model}; turbulence on; printCoeffs on; }}\n")
    cyc = "inlet { type cyclic; } outlet { type cyclic; } front { type wedge; } back { type wedge; } axis { type empty; }"
    k0 = 1.5 * (0.05 * U) ** 2; e0 = 0.09 ** 0.75 * k0 ** 1.5 / (0.07 * D); o0 = e0 / (0.09 * k0)
    w(f"{c}/0/U", "volVectorField", "U", f"dimensions [0 1 -1 0 0 0 0]; internalField uniform ({U} 0 0);\nboundaryField {{ wall {{ type noSlip; }} {cyc} }}\n")
    w(f"{c}/0/p", "volScalarField", "p", f"dimensions [0 2 -2 0 0 0 0]; internalField uniform 0;\nboundaryField {{ wall {{ type zeroGradient; }} {cyc} }}\n")
    if model != "laminar":
        nutw = (f"type nutkRoughWallFunction; Ks uniform {EPS}; Cs uniform {cs}; value uniform 0;" if rough and model == "kEpsilon"
                else "type nutkWallFunction; value uniform 0;" if model == "kEpsilon" else "type nutLowReWallFunction; value uniform 0;")
        w(f"{c}/0/nut", "volScalarField", "nut", f"dimensions [0 2 -1 0 0 0 0]; internalField uniform 0;\nboundaryField {{ wall {{ {nutw} }} {cyc} }}\n")
        kw = "type kqRWallFunction; value uniform %g;" % k0 if model == "kEpsilon" else "type fixedValue; value uniform 1e-12;"
        w(f"{c}/0/k", "volScalarField", "k", f"dimensions [0 2 -2 0 0 0 0]; internalField uniform {k0};\nboundaryField {{ wall {{ {kw} }} {cyc} }}\n")
        if model == "kEpsilon":
            w(f"{c}/0/epsilon", "volScalarField", "epsilon", f"dimensions [0 2 -3 0 0 0 0]; internalField uniform {e0};\nboundaryField {{ wall {{ type epsilonWallFunction; value uniform {e0}; }} {cyc} }}\n")
        else:
            w(f"{c}/0/omega", "volScalarField", "omega", f"dimensions [0 0 -1 0 0 0 0]; internalField uniform {o0};\nboundaryField {{ wall {{ type omegaWallFunction; value uniform {o0}; }} {cyc} }}\n")
    sh(c, "blockMesh", "log.blockMesh")
    sh(c, "checkMesh", "log.checkMesh")
    sh(c, "simpleFoam", "log.simpleFoam")
    sh(c, "foamToVTK -latestTime -legacy -noFaceZones", "log.vtk")
    meta = dict(name=name, U=U, nu=nu, model=model, nr=nr, rough=rough, grade=grade, D=D, cs=cs)
    json.dump(meta, open(os.path.join(c, "meta.json"), "w"), indent=1)
    print("done", name)


def run_straight():
    for fr in FLOWS:
        straight(f"turb_{int(fr * 100)}", vel(fr), NU, "kEpsilon", NR_BASE)
    for nr in NR_STUDY:
        if nr != NR_BASE:
            straight(f"mesh_{nr}", vel(1.0), NU, "kEpsilon", nr)
    straight("smooth_ke", vel(1.0), NU, "kEpsilon", NR_BASE, rough=False)
    straight("turb_cs1", vel(1.0), NU, "kEpsilon", NR_BASE, cs=1.0)      # roughness constant 1.0 (irregular roughness) instead of 0.5
    straight("lam_60", vel(1.0), MU_LAM / RHO, "laminar", 30, iters=3000)
    # smooth-wall low-Re SST, wall-resolved: four meshes, first cell from y+ about 4 down to about 0.2
    for nm, nr, g in SST_MESHES:
        straight(nm, vel(1.0), NU, "kOmegaSST", nr, rough=False, grade=g, iters=8000)

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "straight"
    if what == "straight": run_straight()
    elif what == "one": straight(sys.argv[2], vel(float(sys.argv[3])), NU, "kEpsilon", int(sys.argv[4]))
    elif what == "bend":
        import bend; bend.run()
