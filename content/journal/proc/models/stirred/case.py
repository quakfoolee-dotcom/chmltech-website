"""Write an OpenFOAM v1912 case for one impeller and one mesh level (steady MRF, simpleFoam, k-epsilon).

Usage: python3 case.py <rushton|pbt|hydrofoil> <coarse|medium|fine> [model]  -> cases/<imp>_<level>[_<model>]/
Mesh: polar sector of the tank (blockMesh, arcs), cyclic faces at both ends, impeller cut in by snappyHexMesh as
zero-thickness walls (faceZone baffles), tank baffles made from mesh faces (createBaffles), MRF cell zone a cylinder.
"""
import math, os, shutil, subprocess, sys
import reactor as R
import geometry as G

HERE = os.path.dirname(os.path.abspath(__file__))
# background cells: radial inside the baffle edge, radial across the baffle, per 45 deg, below z1, above z1; snappy levels
LEVELS = {
    "coarse": dict(nr1=26, nr2=6, nt45=14, nz1=14, nz2=38, surf=2, region=1),
    "medium": dict(nr1=36, nr2=8, nt45=20, nz1=20, nz2=52, surf=2, region=1),
    "fine":   dict(nr1=50, nr2=10, nt45=28, nz1=28, nz2=72, surf=2, region=1),
}
HDR = """FoamFile
{{
    version     2.0;
    format      ascii;
    class       {cls};
    object      {obj};
}}
"""


def hdr(cls, obj): return HDR.format(cls=cls, obj=obj)


def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(text)


def block_mesh(imp, L):
    th_tot = R.SECTOR[imp]; ntb = int(round(th_tot / 45))
    rr = [R.R_SHAFT, R.R - R.B, R.R]
    z1 = R.C - 0.15
    zz = [0.0, z1, R.H]
    ths = [math.radians(45 * i) for i in range(ntb + 1)]
    idx = {}; verts = []
    for iz, z in enumerate(zz):
        for ir, r in enumerate(rr):
            for it, t in enumerate(ths):
                idx[(iz, ir, it)] = len(verts); verts.append((r * math.cos(t), r * math.sin(t), z))
    nr = [L["nr1"], L["nr2"]]; nz = [L["nz1"], L["nz2"]]
    blocks, edges = [], []
    faces = {k: [] for k in ("outerWall", "shaft", "core", "bottom", "top", "cyc0", "cyc1")}
    for iz in range(2):
        for ir in range(2):
            for it in range(ntb):
                v = [idx[(iz, ir, it)], idx[(iz, ir + 1, it)], idx[(iz, ir + 1, it + 1)], idx[(iz, ir, it + 1)],
                     idx[(iz + 1, ir, it)], idx[(iz + 1, ir + 1, it)], idx[(iz + 1, ir + 1, it + 1)], idx[(iz + 1, ir, it + 1)]]
                blocks.append(f"    hex ({' '.join(map(str, v))}) ({nr[ir]} {L['nt45']} {nz[iz]}) simpleGrading (1 1 1)")
                if ir == 1: faces["outerWall"].append((v[1], v[2], v[6], v[5]))
                if ir == 0: faces["shaft" if iz == 1 else "core"].append((v[0], v[4], v[7], v[3]))
                if iz == 0: faces["bottom"].append((v[0], v[3], v[2], v[1]))
                if iz == 1: faces["top"].append((v[4], v[5], v[6], v[7]))
                if it == 0: faces["cyc0"].append((v[0], v[1], v[5], v[4]))
                if it == ntb - 1: faces["cyc1"].append((v[3], v[7], v[6], v[2]))
    for iz in range(3):
        for ir in range(3):
            for it in range(ntb):
                r, z = rr[ir], zz[iz]; tm = 0.5 * (ths[it] + ths[it + 1])
                edges.append(f"    arc {idx[(iz, ir, it)]} {idx[(iz, ir, it + 1)]} ({r * math.cos(tm):.9f} {r * math.sin(tm):.9f} {z:.9f})")
    ptype = {"outerWall": "wall", "shaft": "wall", "core": "wall", "bottom": "wall", "top": "wall"}
    bnd = []
    for k, fl in faces.items():
        fs = "\n".join(f"            ({' '.join(map(str, f))})" for f in fl)
        if k.startswith("cyc"):
            other = "cyc1" if k == "cyc0" else "cyc0"
            bnd.append(f"    {k}\n    {{\n        type cyclic;\n        neighbourPatch {other};\n        transform rotational;\n"
                       f"        rotationAxis (0 0 1);\n        rotationCentre (0 0 0);\n        faces\n        (\n{fs}\n        );\n    }}")
        else:
            bnd.append(f"    {k}\n    {{\n        type {ptype[k]};\n        faces\n        (\n{fs}\n        );\n    }}")
    vs = "\n".join(f"    ({x:.9f} {y:.9f} {z:.9f})" for x, y, z in verts)
    return (hdr("dictionary", "blockMeshDict") + "convertToMeters 1;\n\nvertices\n(\n" + vs + "\n);\n\nblocks\n(\n" +
            "\n".join(blocks) + "\n);\n\nedges\n(\n" + "\n".join(edges) + "\n);\n\nboundary\n(\n" + "\n".join(bnd) +
            "\n);\n\nmergePatchPairs\n(\n);\n")


def snappy(imp, L):
    tm = math.radians(R.SECTOR[imp] / 2 + 7.3)
    loc = (0.83 * math.cos(tm), 0.83 * math.sin(tm), 1.83)
    return hdr("dictionary", "snappyHexMeshDict") + f"""
castellatedMesh true;
snap            true;
addLayers       false;

geometry
{{
    impeller.stl {{ type triSurfaceMesh; name impeller; }}
    zoneRegion
    {{
        type searchableCylinder;
        point1 (0 0 {R.C - 0.17:.6f});
        point2 (0 0 {R.C + 0.17:.6f});
        radius {R.D / 2 + 0.07:.6f};
    }}
}}

castellatedMeshControls
{{
    maxLocalCells 2000000;
    maxGlobalCells 4000000;
    minRefinementCells 0;
    maxLoadUnbalance 0.10;
    nCellsBetweenLevels 2;
    features ();
    refinementSurfaces
    {{
        impeller
        {{
            level ({L['surf']} {L['surf']});
            faceZone impellerZone;
            faceType baffle;
            patchInfo {{ type wall; }}
        }}
    }}
    resolveFeatureAngle 30;
    refinementRegions
    {{
        zoneRegion {{ mode inside; levels ((1E15 {L['region']})); }}
    }}
    locationInMesh ({loc[0]:.6f} {loc[1]:.6f} {loc[2]:.6f});
    allowFreeStandingZoneFaces true;
}}

snapControls
{{
    nSmoothPatch 3;
    tolerance 2.0;
    nSolveIter 60;
    nRelaxIter 5;
    nFeatureSnapIter 10;
    implicitFeatureSnap true;
    explicitFeatureSnap false;
    multiRegionFeatureSnap false;
}}

addLayersControls
{{
    relativeSizes true;
    layers {{ }}
    expansionRatio 1.2;
    finalLayerThickness 0.5;
    minThickness 0.1;
    nGrow 0;
    featureAngle 60;
    nRelaxIter 3;
    nSmoothSurfaceNormals 1;
    nSmoothNormals 3;
    nSmoothThickness 10;
    maxFaceThicknessRatio 0.5;
    maxThicknessToMedialRatio 0.3;
    minMedialAxisAngle 90;
    nBufferCellsNoExtrude 0;
    nLayerIter 50;
}}

meshQualityControls
{{
    maxNonOrtho 65;
    maxBoundarySkewness 20;
    maxInternalSkewness 4;
    maxConcave 80;
    minVol 1e-13;
    minTetQuality -1e30;
    minArea -1;
    minTwist 0.02;
    minDeterminant 0.001;
    minFaceWeight 0.05;
    minVolRatio 0.01;
    minTriangleTwist -1;
    nSmoothScale 4;
    errorReduction 0.75;
    relaxed {{ maxNonOrtho 75; }}
}}

mergeTolerance 1e-6;
"""


def common(case, imp, model):
    sysd, cst, z0 = os.path.join(case, "system"), os.path.join(case, "constant"), os.path.join(case, "0.orig")
    w(os.path.join(sysd, "controlDict"), hdr("dictionary", "controlDict") + """
application     simpleFoam;
startFrom       latestTime;
startTime       0;
stopAt          endTime;
endTime         3000;
deltaT          1;
writeControl    timeStep;
writeInterval   100;
purgeWrite      2;
writeFormat     ascii;
writePrecision  8;
writeCompression off;
timeFormat      general;
timePrecision   6;
runTimeModifiable true;
""")
    w(os.path.join(sysd, "fvSchemes"), hdr("dictionary", "fvSchemes") + """
ddtSchemes { default steadyState; }
gradSchemes { default Gauss linear; grad(U) cellLimited Gauss linear 1; }
divSchemes
{
    default none;
    div(phi,U) bounded Gauss linearUpwind grad(U);
    div(phi,k) bounded Gauss upwind;
    div(phi,epsilon) bounded Gauss upwind;
    div(phi,omega) bounded Gauss upwind;
    div((nuEff*dev2(T(grad(U))))) Gauss linear;
}
laplacianSchemes { default Gauss linear limited corrected 0.5; }
interpolationSchemes { default linear; }
snGradSchemes { default limited corrected 0.5; }
wallDist { method meshWave; }
""")
    w(os.path.join(sysd, "fvSolution"), hdr("dictionary", "fvSolution") + """
solvers
{
    p
    {
        solver GAMG;
        smoother GaussSeidel;
        tolerance 1e-8;
        relTol 0.05;
        minIter 1;
    }
    U
    {
        solver smoothSolver;
        smoother symGaussSeidel;
        tolerance 1e-9;
        relTol 0.1;
        minIter 1;
    }
    k
    {
        solver smoothSolver;
        smoother symGaussSeidel;
        tolerance 1e-9;
        relTol 0.1;
        minIter 1;
    }
    epsilon
    {
        solver smoothSolver;
        smoother symGaussSeidel;
        tolerance 1e-9;
        relTol 0.1;
        minIter 1;
    }
    omega
    {
        solver smoothSolver;
        smoother symGaussSeidel;
        tolerance 1e-9;
        relTol 0.1;
        minIter 1;
    }
}
SIMPLE
{
    nNonOrthogonalCorrectors 1;
    consistent no;
    pRefPoint (0.9 0.1 2.2);
    pRefValue 0;
}
relaxationFactors
{
    fields { p 0.3; }
    equations { U 0.6; k 0.6; epsilon 0.6; omega 0.6; }
}
""")
    rasm = {"kEpsilon": "kEpsilon", "realizableKE": "realizableKE", "kOmegaSST": "kOmegaSST"}[model]
    w(os.path.join(cst, "turbulenceProperties"), hdr("dictionary", "turbulenceProperties") + f"""
simulationType RAS;
RAS
{{
    RASModel {rasm};
    turbulence on;
    printCoeffs on;
}}
""")
    w(os.path.join(cst, "transportProperties"), hdr("dictionary", "transportProperties") +
      f"\ntransportModel Newtonian;\nnu {R.NU:.6e};\n")
    w(os.path.join(cst, "MRFProperties"), hdr("dictionary", "MRFProperties") + f"""
MRF1
{{
    cellZone    mrf;
    active      yes;
    nonRotatingPatches ();
    origin    (0 0 0);
    axis      (0 0 1);
    omega     {R.OMEGA:.8f};
}}
""")
    # fields
    walls_fixed = ["outerWall", "bottom", "baffles", "baffles_slave", "impeller", "impeller_slave"]
    k0 = (0.05 * R.OMEGA * R.D / 2) ** 2; e0 = 0.09 ** 0.75 * k0 ** 1.5 / (0.07 * R.D); om0 = e0 / (0.09 * k0)

    def bf(entries):
        return "boundaryField\n{\n" + "".join(f"    {n}\n    {{\n{b}    }}\n" for n, b in entries) + "}\n"
    cyc = [("cyc0", "        type cyclic;\n"), ("cyc1", "        type cyclic;\n")]
    U = [(n, "        type noSlip;\n") for n in walls_fixed]
    U[-2] = ("impeller", "        type fixedValue;\n        value uniform (0 0 0);\n")
    U[-1] = ("impeller_slave", "        type fixedValue;\n        value uniform (0 0 0);\n")
    U += [("shaft", f"        type rotatingWallVelocity;\n        origin (0 0 0);\n        axis (0 0 1);\n        omega {R.OMEGA:.8f};\n        value uniform (0 0 0);\n"),
          ("core", "        type slip;\n"), ("top", "        type slip;\n")] + cyc
    w(os.path.join(z0, "U"), hdr("volVectorField", "U") + "dimensions [0 1 -1 0 0 0 0];\ninternalField uniform (0 0 0);\n" + bf(U))
    P = [(n, "        type zeroGradient;\n") for n in walls_fixed + ["shaft", "core"]] + [("top", "        type slip;\n")] + cyc
    w(os.path.join(z0, "p"), hdr("volScalarField", "p") + "dimensions [0 2 -2 0 0 0 0];\ninternalField uniform 0;\n" + bf(P))
    allw = walls_fixed + ["shaft"]

    def turb(name, wf, val, dims):
        e = [(n, f"        type {wf};\n        value uniform {val:.6e};\n") for n in allw]
        e += [("core", "        type zeroGradient;\n"), ("top", "        type zeroGradient;\n")] + cyc
        w(os.path.join(z0, name), hdr("volScalarField", name) + f"dimensions {dims};\ninternalField uniform {val:.6e};\n" + bf(e))
    turb("k", "kqRWallFunction", k0, "[0 2 -2 0 0 0 0]")
    turb("epsilon", "epsilonWallFunction", e0, "[0 2 -3 0 0 0 0]")
    turb("omega", "omegaWallFunction", om0, "[0 0 -1 0 0 0 0]")
    turb("nut", "nutkWallFunction", 0.0, "[0 2 -1 0 0 0 0]")
    w(os.path.join(sysd, "topoSetDict"), hdr("dictionary", "topoSetDict") + f"""
actions
(
    {{
        name mrfCells;
        type cellSet;
        action new;
        source cylinderToCell;
        sourceInfo
        {{
            p1 (0 0 {R.MRF_Z[0]:.6f});
            p2 (0 0 {R.MRF_Z[1]:.6f});
            radius {R.MRF_R:.6f};
        }}
    }}
    {{
        name mrf;
        type cellZoneSet;
        action new;
        source setToCellZone;
        sourceInfo {{ set mrfCells; }}
    }}
    {{
        name baffleZone;
        type faceZoneSet;
        action new;
        source setToFaceZone;
        sourceInfo {{ faceSet baffleFaces; }}
    }}
);
""")
    w(os.path.join(sysd, "createBafflesDict"), hdr("dictionary", "createBafflesDict") + """
internalFacesOnly true;
baffles
{
    tankBaffles
    {
        type faceZone;
        zoneName baffleZone;
        patches
        {
            master { name baffles; type wall; }
            slave  { name baffles_slave; type wall; }
        }
    }
}
""")


def make(imp, level, model="kEpsilon"):
    L = LEVELS[level]
    name = f"{imp}_{level}" + ("" if model == "kEpsilon" else "_" + model)
    case = os.path.join(HERE, "cases", name)
    if os.path.exists(case): shutil.rmtree(case)
    os.makedirs(os.path.join(case, "constant", "triSurface"))
    G.write_stl(G.SURF[imp](), os.path.join(case, "constant", "triSurface", "impeller.stl"), "impeller")
    w(os.path.join(case, "system", "blockMeshDict"), block_mesh(imp, L))
    w(os.path.join(case, "system", "snappyHexMeshDict"), snappy(imp, L))
    common(case, imp, model)
    open(os.path.join(case, "case.foam"), "w").close()
    return case


if __name__ == "__main__":
    m = sys.argv[3] if len(sys.argv) > 3 else "kEpsilon"
    print(make(sys.argv[1], sys.argv[2], m))
