"""Write an OpenFOAM v1912 case for one jacket channel (Chmltech Online Journal, Vol. 106, Issue 26).

Flow: simpleFoam, steady incompressible RANS with constant water properties at the jacket's mean temperature (the water
warms only 9.5 K through the jacket, so buoyancy and property changes are left out). Wall-resolved k-omega SST (Menter
1994) unless another model is named. Inlet and outlet are a cyclic (periodic) pair and a uniform body force
(meanVelocityForce) holds the mean velocity, so the short domain carries fully developed flow exactly. Temperature is solved afterwards on this flow
by thermal.py (periodic fully developed, walls at constant temperature).

Usage: python3 case.py <family> <level> [model]
  family: pipe (validation: circular pipe, heated all round), halfpipe, plain, dimple
  level : coarse, medium, fine
  model : kOmegaSST (default), LaunderSharmaKE
"""
import json, math, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import jacket as J, meshes as M

LEVELS = {"coarse": 0, "medium": 1, "fine": 2}
ITER_SEGMENT = 250


def spec(family, level):
    s = math.sqrt(2) ** (LEVELS[level] - (1 if family == "dimple" else 0))   # the 3D dimple cell starts a level lower
    g = J.geometry()
    if family in ("pipe", "halfpipe"):
        R = J.HP_R
        d = g["halfpipe"]
        if family == "pipe":
            ub, dh = d["v"], 2 * R          # same water speed as the half-pipe; a full circle of diameter 2R
            patches = {"flat": ("sym", "symmetryPlane"), "arc": ("vessel", "wall")}
        else:
            ub, dh = d["v"], d["Dh"]
            patches = {"flat": ("vessel", "wall"), "arc": ("pipewall", "wall")}
        L, nz = 0.02, 4
        nc, ny, nr = round(20 * s), round(40 * s), round(32 * s)
        first = 6e-6 / s
        bm = M.halfdisc(R, L, nz, nc, ny, nr, first, patches, 0)
        heated, adiabatic = ["vessel"], ([] if family == "pipe" else ["pipewall"])
        sym = ["sym"] if family == "pipe" else []
        cyclic = []
        heated_area_per_length = math.pi * R if family == "pipe" else 2 * R     # half disc: half the pipe perimeter
        flow_area = math.pi * R ** 2 / 2
    elif family == "plain":
        d = g["plain"]
        ub, dh = d["v"], d["Dh"]
        L, nz = 0.02, 2
        nx, nyy = round(96 * s), round(48 * s)
        first = 2e-5 / s
        bm = M.rect(d["width"], d["gap"], L, nz, nx, nyy, first, 0)
        heated, adiabatic, sym, cyclic = ["vessel"], ["shell", "baffles"], [], []
        heated_area_per_length, flow_area = d["width"], d["area"]
    elif family == "dimple":
        d = g["dimple"]
        P, G, r = J.DJ_PITCH, J.DJ_GAP, J.DJ_POST_D / 2
        W, L = P * math.sqrt(3), 2 * P
        n_long, n_short, nr = round(12 * s), round(7 * s), round(6 * s)
        ng, first = round(36 * s), 1e-5 / s
        bm = M.dimple_blocks(P, G, r, n_long, n_short, nr, ng, first, 2e-4 / s)
        centres = M.dimple_posts(P)
        v_fluid = W * G * L - len(centres) * math.pi * r ** 2 * G
        ub, dh = d["v"], d["Dh"]
        heated, adiabatic, sym, cyclic = ["vessel"], ["sheet", "posts"], [], ["side0", "side1"]
        heated_area_per_length, flow_area = W, W * G
        sp = dict(family=family, level=level, ub=ub, ubar=ub * W * G * L / v_fluid, dh=dh, L=L, blockMesh=bm,
                  heated=heated, adiabatic=adiabatic, sym=sym, cyclic=cyclic, cyclic_pairs=[["side0", "side1", 0]],
                  first=first, heated_area_per_length=heated_area_per_length, flow_area=flow_area,
                  posts=centres, post_r=r, width=W, gap=G, pitch=P, createPatch=M.create_patch_dict(W, L))
        return sp
    else:
        raise SystemExit(f"unknown family {family}")
    return dict(family=family, level=level, ub=ub, dh=dh, L=L, blockMesh=bm, heated=heated, adiabatic=adiabatic,
                sym=sym, cyclic=cyclic, first=first, heated_area_per_length=heated_area_per_length, flow_area=flow_area)


H = lambda cls, obj, loc="": f"""FoamFile
{{
    version     2.0;
    format      ascii;
    class       {cls};
    {('location    "' + loc + '";') if loc else ''}
    object      {obj};
}}
"""


def write(case, sp, model="kOmegaSST"):
    for d in ("system", "constant", "0.orig"):
        os.makedirs(os.path.join(case, d), exist_ok=True)
    w = lambda rel, txt: open(os.path.join(case, rel), "w").write(txt)
    w("system/blockMeshDict", sp["blockMesh"])
    if sp.get("createPatch"): w("system/createPatchDict", sp["createPatch"])
    if sp.get("snappy"):
        os.makedirs(os.path.join(case, "constant", "triSurface"), exist_ok=True)
        w("constant/triSurface/posts.stl", sp["stl"]); w("system/snappyHexMeshDict", sp["snappy"])
        w("system/meshQualityDict", H("dictionary", "meshQualityDict") + "#includeEtc \"caseDicts/mesh/generation/meshQualityDict\"\n")
    w("system/controlDict", H("dictionary", "controlDict") + f"""
application     simpleFoam;
startFrom       latestTime;
startTime       0;
stopAt          endTime;
endTime         {ITER_SEGMENT};
deltaT          1;
writeControl    timeStep;
writeInterval   {ITER_SEGMENT};
purgeWrite      2;
writeFormat     ascii;
writePrecision  10;
writeCompression off;
timeFormat      general;
timePrecision   8;
runTimeModifiable true;
libs ("libmeshTools.so");
""")
    turb = "k omega" if model == "kOmegaSST" else "k epsilon"
    w("system/fvSchemes", H("dictionary", "fvSchemes") + f"""
ddtSchemes {{ default steadyState; }}
gradSchemes {{ default Gauss linear; grad(U) cellLimited Gauss linear 1; }}
divSchemes
{{
    default         none;
    div(phi,U)      bounded Gauss linearUpwind grad(U);
    div(phi,k)      bounded Gauss limitedLinear 1;
    div(phi,omega)  bounded Gauss limitedLinear 1;
    div(phi,epsilon) bounded Gauss limitedLinear 1;
    div((nuEff*dev2(T(grad(U))))) Gauss linear;
}}
laplacianSchemes {{ default Gauss linear corrected; }}
interpolationSchemes {{ default linear; }}
snGradSchemes {{ default corrected; }}
wallDist {{ method meshWave; }}
""")
    w("system/fvSolution", H("dictionary", "fvSolution") + """
solvers
{
    p { solver GAMG; smoother GaussSeidel; tolerance 1e-10; relTol 0.01; minIter 1; }
    "(U|k|omega|epsilon)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-12; relTol 0.05; minIter 1; }
}
SIMPLE
{
    nNonOrthogonalCorrectors 0;
    consistent      yes;
    pRefCell        0;
    pRefValue       0;
}
relaxationFactors
{
    equations { U 0.95; "(k|omega|epsilon)" 0.8; }
    fields { p 1; }
}
""")
    w("system/fvOptions", H("dictionary", "fvOptions") + f"""
momentumSource
{{
    type            meanVelocityForce;
    selectionMode   all;
    fields          (U);
    Ubar            (0 0 {sp.get('ubar', sp['ub']):.8g});
}}
""")
    w("constant/transportProperties", H("dictionary", "transportProperties") + f"""
transportModel  Newtonian;
nu              [0 2 -1 0 0 0 0] {J.NU:.8g};
""")
    w("constant/turbulenceProperties", H("dictionary", "turbulenceProperties") + f"""
simulationType RAS;
RAS {{ RASModel {model}; turbulence on; printCoeffs on; }}
""")
    ub, dh = sp["ub"], sp["dh"]
    k0 = 1.5 * (0.05 * ub) ** 2
    om0 = math.sqrt(k0) / (0.09 ** 0.25 * 0.07 * dh)
    ep0 = 0.09 * k0 * om0
    walls = sp["heated"] + sp["adiabatic"]

    def field(name, cls, dim, internal, inlet, outlet, wall, heated=None):
        b = "    inlet { type cyclic; }\n    outlet { type cyclic; }\n"
        for p in walls:
            wv = heated if (heated and p in sp["heated"]) else wall
            if name == "nut" and p == "posts": wv = "type nutUSpaldingWallFunction; value uniform 0;"
            b += f"    {p} {{ {wv} }}\n"
        for p in sp["sym"]: b += f"    {p} {{ type symmetryPlane; }}\n"
        for p in sp["cyclic"]: b += f"    {p} {{ type cyclic; }}\n"
        w(f"0.orig/{name}", H(cls, name, "0") + f"dimensions {dim};\ninternalField {internal};\nboundaryField\n{{\n{b}}}\n")

    mapped = "type mapped; interpolationScheme cell; setAverage false; average {avg}; value {val};"
    field("U", "volVectorField", "[0 1 -1 0 0 0 0]", f"uniform (0 0 {ub:.6g})",
          f"type mapped; interpolationScheme cell; setAverage true; average (0 0 {ub:.6g}); value uniform (0 0 {ub:.6g});",
          "type inletOutlet; inletValue uniform (0 0 0); value uniform (0 0 0);", "type noSlip;")
    field("p", "volScalarField", "[0 2 -2 0 0 0 0]", "uniform 0", "type zeroGradient;",
          "type fixedValue; value uniform 0;", "type zeroGradient;")
    field("k", "volScalarField", "[0 2 -2 0 0 0 0]", f"uniform {k0:.6g}",
          mapped.format(avg=f"{k0:.6g}", val=f"uniform {k0:.6g}"), f"type inletOutlet; inletValue uniform {k0:.6g}; value uniform {k0:.6g};",
          "type fixedValue; value uniform 1e-12;")
    if model == "kOmegaSST":
        field("omega", "volScalarField", "[0 0 -1 0 0 0 0]", f"uniform {om0:.6g}",
              mapped.format(avg=f"{om0:.6g}", val=f"uniform {om0:.6g}"), f"type inletOutlet; inletValue uniform {om0:.6g}; value uniform {om0:.6g};",
              f"type omegaWallFunction; value uniform {om0:.6g};")
        nutwall = "type nutLowReWallFunction; value uniform 0;"
    else:
        field("epsilon", "volScalarField", "[0 2 -3 0 0 0 0]", f"uniform {ep0:.6g}",
              mapped.format(avg=f"{ep0:.6g}", val=f"uniform {ep0:.6g}"), f"type inletOutlet; inletValue uniform {ep0:.6g}; value uniform {ep0:.6g};",
              "type fixedValue; value uniform 1e-12;")
        nutwall = "type fixedValue; value uniform 0;"
    field("nut", "volScalarField", "[0 2 -1 0 0 0 0]", "uniform 0", "type calculated; value uniform 0;",
          "type calculated; value uniform 0;", nutwall)
    meta = {k: v for k, v in sp.items() if k not in ("blockMesh", "stl", "snappy", "createPatch")}
    meta["model"] = model
    json.dump(meta, open(os.path.join(case, "case.json"), "w"), indent=1)


def name(family, level, model="kOmegaSST"):
    return f"{family}_{level}" + ("" if model == "kOmegaSST" else "_" + model)


if __name__ == "__main__":
    fam, lev = sys.argv[1], sys.argv[2]
    model = sys.argv[3] if len(sys.argv) > 3 else "kOmegaSST"
    case = os.path.join(HERE, "cases", name(fam, lev, model))
    write(case, spec(fam, lev), model)
    print(case)
