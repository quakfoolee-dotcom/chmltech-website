"""Backward-facing step (Driver & Seegmiller 1985 geometry, NASA TMR set-up) for OpenFOAM v1912 simpleFoam.

Usage: python3 make_case.py <case_dir> <model> <level>
  model: kEpsilon | RNGkEpsilon | realizableKE | kOmega | kOmegaSST | SpalartAllmaras
  level: coarse | medium | fine   (wall-normal first cell is kept the same on all levels: wall-function grid)
Geometry in step heights H = 12.7 mm: inlet 120 H upstream of the step, outlet 50 H downstream,
channel 8 H high upstream and 9 H downstream (expansion ratio 1.125, top wall straight).
"""
import math, os, sys

H = 0.0127                     # m
UREF = 44.2                    # m/s, reference centre-channel speed at x = -4 H (experiment)
RE_H = 36000.0
NU = UREF * H / RE_H           # 1.559e-5 m2/s
U_IN = float(os.environ.get("U_IN", "41.43"))   # uniform inlet; tuned so the core speed at x=-4H is ~UREF
I_IN = 0.001                   # inlet turbulence intensity
NUT_RATIO = 0.21               # inlet nut/nu (consistent with SA nuTilda = 3 nu)
X_UP, X_DN, H_UP, H_DN = 120.0, 50.0, 8.0, 9.0
FIRST_WALL = 0.03              # first cell normal to the walls and the shear layer, in H
DX_STEP = 0.04                 # streamwise cell size at the step, in H
LEVELS = {"coarse": 0.7, "medium": 1.0, "fine": 1.41, "resolved": 1.0}
RESOLVED = dict(first=0.0008, ny_lo=60, ny_hi=140)   # wall-resolved grid: first cell y+ about 1
BASE = dict(nx_up=150, nx_dn=260, ny_lo=24, ny_hi=90)


def ratio(L, n, a):
    """Geometric series of n cells, first cell a, total L: return expansion ratio last/first."""
    if n * a >= L - 1e-12: return 1.0          # cannot cluster: uniform cells (first cell slightly below a)
    lo, hi = (1.0 + 1e-9, 2.0) if n * a < L else (0.01, 1.0 - 1e-9)
    for _ in range(200):
        q = 0.5 * (lo + hi)
        s = a * (q ** n - 1) / (q - 1)
        if (s < L) == (n * a < L): lo = q
        else: hi = q
    return q ** (n - 1)


def counts(level):
    f = LEVELS[level]
    c = {k: max(8, int(round(v * f))) for k, v in BASE.items()}
    if level == "resolved": c.update(ny_lo=RESOLVED["ny_lo"], ny_hi=RESOLVED["ny_hi"])
    for k in ("ny_lo", "ny_hi"): c[k] += c[k] % 2
    return c


def header(cls, obj, loc=None):
    l = f' location "{loc}";' if loc else ""
    return f'FoamFile\n{{\n    version 2.0;\n    format ascii;\n    class {cls};\n   {l}\n    object {obj};\n}}\n'


def write(case, model, level):
    c = counts(level)
    for d in ("0", "constant", "system"): os.makedirs(os.path.join(case, d), exist_ok=True)
    W = lambda p, s: open(os.path.join(case, p), "w").write(s)
    r_up = 1.0 / ratio(X_UP, c["nx_up"], DX_STEP)
    r_dn = ratio(X_DN, c["nx_dn"], DX_STEP)
    fw = RESOLVED["first"] if level == "resolved" else FIRST_WALL
    r_lo = ratio(0.5, c["ny_lo"] // 2, fw)
    r_hi = ratio(H_UP / 2, c["ny_hi"] // 2, fw)
    v = [(-X_UP, 1), (0, 1), (0, 1 + H_UP), (-X_UP, 1 + H_UP), (0, 0), (X_DN, 0), (X_DN, 1), (X_DN, 1 + H_UP)]
    verts = " ".join(f"({x} {y} 0)" for x, y in v) + " " + " ".join(f"({x} {y} 1)" for x, y in v)
    hx = lambda a: "hex (" + " ".join(str(i) for i in a) + " " + " ".join(str(i + 8) for i in a) + ")"
    yg = lambda r: f"((0.5 0.5 {r:.6g}) (0.5 0.5 {1 / r:.6g}))"
    W("system/blockMeshDict", header("dictionary", "blockMeshDict") + f"""convertToMeters {H};
vertices ({verts});
blocks (
 {hx([0, 1, 2, 3])} ({c['nx_up']} {c['ny_hi']} 1) simpleGrading ({r_up:.6g} {yg(r_hi)} 1)
 {hx([4, 5, 6, 1])} ({c['nx_dn']} {c['ny_lo']} 1) simpleGrading ({r_dn:.6g} {yg(r_lo)} 1)
 {hx([1, 6, 7, 2])} ({c['nx_dn']} {c['ny_hi']} 1) simpleGrading ({r_dn:.6g} {yg(r_hi)} 1)
);
boundary (
 inlet {{ type patch; faces ((0 8 11 3)); }}
 outlet {{ type patch; faces ((5 6 14 13) (6 7 15 14)); }}
 lowerWall {{ type wall; faces ((4 12 13 5)); }}
 walls {{ type wall; faces ((0 1 9 8) (4 1 9 12) (3 11 10 2) (2 10 15 7)); }}
 frontAndBack {{ type empty; faces ((0 3 2 1) (8 9 10 11) (4 1 6 5) (12 13 14 9) (1 2 7 6) (9 14 15 10)); }}
);
""")
    k_in = 1.5 * (I_IN * U_IN) ** 2
    nut_in = NUT_RATIO * NU
    eps_in = 0.09 * k_in ** 2 / nut_in
    om_in = k_in / nut_in
    nt_in = 3 * NU
    W("constant/transportProperties", header("dictionary", "transportProperties") + f"transportModel Newtonian;\nnu {NU:.6g};\n")
    W("constant/turbulenceProperties", header("dictionary", "turbulenceProperties") +
      f"simulationType RAS;\nRAS\n{{\n    RASModel {model};\n    turbulence on;\n    printCoeffs on;\n}}\n")
    wallsU = "type noSlip;"
    def field(name, cls, dim, internal, inlet, wall, outlet="type zeroGradient;"):
        W(f"0/{name}", header(cls, name, "0") + f"dimensions {dim};\ninternalField {internal};\nboundaryField {{\n"
          f" inlet {{ {inlet} }}\n outlet {{ {outlet} }}\n lowerWall {{ {wall} }}\n walls {{ {wall} }}\n frontAndBack {{ type empty; }}\n}}\n")
    field("U", "volVectorField", "[0 1 -1 0 0 0 0]", f"uniform ({U_IN} 0 0)", f"type fixedValue; value uniform ({U_IN} 0 0);", wallsU,
          f"type inletOutlet; inletValue uniform (0 0 0); value uniform ({U_IN} 0 0);")
    field("p", "volScalarField", "[0 2 -2 0 0 0 0]", "uniform 0", "type zeroGradient;", "type zeroGradient;",
          "type fixedValue; value uniform 0;")
    nutw = "type nutUSpaldingWallFunction; value uniform 0;"
    field("nut", "volScalarField", "[0 2 -1 0 0 0 0]", "uniform 0", "type calculated; value uniform 0;", nutw,
          "type calculated; value uniform 0;")
    io = lambda v: f"type inletOutlet; inletValue uniform {v:.6g}; value uniform {v:.6g};"
    if model != "SpalartAllmaras":
        field("k", "volScalarField", "[0 2 -2 0 0 0 0]", f"uniform {k_in:.6g}", f"type fixedValue; value uniform {k_in:.6g};",
              f"type kqRWallFunction; value uniform {k_in:.6g};", io(k_in))
    if model in ("kEpsilon", "RNGkEpsilon", "realizableKE"):
        field("epsilon", "volScalarField", "[0 2 -3 0 0 0 0]", f"uniform {eps_in:.6g}", f"type fixedValue; value uniform {eps_in:.6g};",
              f"type epsilonWallFunction; value uniform {eps_in:.6g};", io(eps_in))
    if model in ("kOmega", "kOmegaSST"):
        field("omega", "volScalarField", "[0 0 -1 0 0 0 0]", f"uniform {om_in:.6g}", f"type fixedValue; value uniform {om_in:.6g};",
              f"type omegaWallFunction; value uniform {om_in:.6g};", io(om_in))
    if model == "SpalartAllmaras":
        field("nuTilda", "volScalarField", "[0 2 -1 0 0 0 0]", f"uniform {nt_in:.6g}", f"type fixedValue; value uniform {nt_in:.6g};",
              "type fixedValue; value uniform 0;", io(nt_in))
    turb = {"kEpsilon": "k epsilon", "RNGkEpsilon": "k epsilon", "realizableKE": "k epsilon", "kOmega": "k omega",
            "kOmegaSST": "k omega", "SpalartAllmaras": "nuTilda"}[model].split()
    tsel = "(" + "|".join(turb) + ")"
    W("system/controlDict", header("dictionary", "controlDict") + f"""application simpleFoam;
startFrom latestTime; startTime 0; stopAt endTime; endTime {int(os.environ.get('NITER', '6000'))}; deltaT 1;
writeControl timeStep; writeInterval {int(os.environ.get('NITER', '6000')) // 4}; purgeWrite 0; writeFormat ascii; writePrecision 8;
writeCompression off; timeFormat general; timePrecision 6; runTimeModifiable true;

""")
    W("system/fvSchemes", header("dictionary", "fvSchemes") + f"""ddtSchemes {{ default steadyState; }}
gradSchemes {{ default Gauss linear; grad(U) cellLimited Gauss linear 1; }}
divSchemes {{ default none; div(phi,U) bounded Gauss linearUpwind grad(U);
 {" ".join(f"div(phi,{t}) bounded Gauss limitedLinear 1;" for t in turb)}
 div((nuEff*dev2(T(grad(U))))) Gauss linear; div(nonlinearStress) Gauss linear; }}
laplacianSchemes {{ default Gauss linear corrected; }}
interpolationSchemes {{ default linear; }}
snGradSchemes {{ default corrected; }}
wallDist {{ method meshWave; }}
""")
    W("system/fvSolution", header("dictionary", "fvSolution") + f"""solvers {{
 p {{ solver GAMG; smoother GaussSeidel; tolerance 1e-8; relTol 0.05; }}
 "(U|{'|'.join(turb)})" {{ solver smoothSolver; smoother symGaussSeidel; tolerance 1e-9; relTol 0.1; minIter 1; }}
}}
SIMPLE {{ nNonOrthogonalCorrectors 0; consistent yes;
 residualControl {{ p 1e-5; U 1e-6; "({'|'.join(turb)})" 1e-6; }} }}
relaxationFactors {{ equations {{ U {os.environ.get("RELAX_U", "0.9")}; ".*" {os.environ.get("RELAX_T", "0.7")}; }} }}
""")
    return c, dict(r_up=r_up, r_dn=r_dn, r_lo=r_lo, r_hi=r_hi)


if __name__ == "__main__":
    case, model, level = sys.argv[1:4]
    c, g = write(case, model, level)
    cells = c["nx_up"] * c["ny_hi"] + c["nx_dn"] * (c["ny_lo"] + c["ny_hi"])
    print(case, model, level, c, cells, {k: round(v, 3) for k, v in g.items()})
