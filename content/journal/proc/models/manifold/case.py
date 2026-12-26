"""Dividing-flow manifold: write, mesh (snappyHexMesh) and solve one case with simpleFoam, k-omega SST, half model.
Base geometry: Tomor & Kristof (2016): header 20 mm, five round ports 10 mm in diameter and 12.5 mm long at 60 mm pitch, closed end, air at 24 degC,
discharging to atmosphere (an open box below the ports). Lengths in mm in this file.
Usage: python3 case.py <name> [d=10 n=5 L1=60 L2=12.5 D=20 U=20.05 end=30 lev=1 it=1500 plate=0 taper=0]"""
import json, math, os, re, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RHO, NU = 1.186, 1.55e-5       # air, 24 degC, 101 kPa
BASE = dict(d=10., n=5, L1=60., L2=12.5, D=20., U=20.05, end=30., up=100., lev=1., it=1500, taper=0.)
def sh(c, cmd, log): return subprocess.run(["bash", "-c", f"source /usr/share/openfoam/etc/bashrc 2>/dev/null; cd {c}; {cmd} > {log} 2>&1"]).returncode
def w(c, rel, t, cls="dictionary"):
    p = f"{c}/{rel}"; os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(f"FoamFile {{ version 2.0; format ascii; class {cls}; object {os.path.basename(rel)}; }}\n{t}")
def geometry(o, c):
    """Closed surface of the fluid (full; the background mesh cuts it at the mid-plane z = 0) split into patches by position."""
    import trimesh as T
    R, r, n = o["D"] / 2, o["d"] / 2, int(o["n"]); xp = o["up"] + o["L1"] * np.arange(n); X = xp[-1] + r + o["end"]; yb = -(R + o["L2"]); hb = 24.
    def cyl(rad, a, b, sec=96): return T.creation.cylinder(radius=rad, segment=(a, b), sections=sec)
    if o["taper"]:           # straight header to the first port, then the floor stays level and the roof falls linearly to a height of taper*D at the end
        from trimesh.boolean import difference
        h = cyl(R, (0, 0, 0), (X, 0, 0)); x0 = xp[0] - o["d"]; ye = -R + o["taper"] * o["D"]
        v = [(x0, R + .01), (X + 1, R + .01), (X + 1, ye)]; tri = T.creation.extrude_polygon(__import__("shapely.geometry", fromlist=["Polygon"]).Polygon(v), 60); tri.apply_translation((0, 0, -30)); h = difference([h, tri], engine="manifold")
    else: h = cyl(R, (0, 0, 0), (X, 0, 0))
    parts = [h] + [cyl(r, (x, 0, 0) if not o["taper"] else (x, -R * .9, 0), (x, yb - 1, 0), 64) for x in xp]
    bx = T.creation.box(bounds=((xp[0] - 24, yb - hb, -24), (xp[-1] + 24, yb, 24))); s = T.boolean.union(parts + [bx], engine="manifold")
    N, Cn = s.face_normals, s.triangles_center; lab = np.full(len(N), "walls", object)
    lab[(Cn[:, 0] < 1e-6) & (N[:, 0] < -.9)] = "inlet"
    lab[(Cn[:, 1] < yb - 1e-3)] = "outlet"
    os.makedirs(f"{c}/constant/triSurface", exist_ok=True)
    with open(f"{c}/constant/triSurface/fluid.stl", "w") as f:
        for q in ("walls", "inlet", "outlet"):
            f.write(f"solid {q}\n")
            for t, nn in zip(s.triangles[lab == q], N[lab == q]): f.write("facet normal %g %g %g\nouter loop\n" % tuple(nn) + "".join("vertex %.8g %.8g %.8g\n" % tuple(v * 1e-3) for v in t) + "endloop\nendfacet\n")
            f.write(f"endsolid {q}\n")
    return xp, X, yb, hb
def make(name, **kw):
    o = {**BASE, **kw}; c = f"{HERE}/cases/{name}"; subprocess.run(["rm", "-rf", c]); os.makedirs(c); xp, X, yb, hb = geometry(o, c)
    h = 1.6 / o["lev"] * o["D"] / 20; m = 1e-3; pad = .37 * h; R = o["D"] / 2
    b0, b1 = np.array([-pad, yb - hb - pad, -pad * 0]), np.array([max(X, xp[-1] + 24) + pad, R + pad, 24 + pad]); nc = np.maximum(1, np.round((b1 - b0) / h)).astype(int)
    v = [(b0[0], b0[1], b0[2]), (b1[0], b0[1], b0[2]), (b1[0], b1[1], b0[2]), (b0[0], b1[1], b0[2])]; v += [(a, b, b1[2]) for a, b, _ in v]
    w(c, "system/blockMeshDict", "convertToMeters 0.001;\nvertices (" + " ".join("(%g %g %g)" % q for q in v) + f");\nblocks (hex (0 1 2 3 4 5 6 7) ({nc[0]} {nc[1]} {nc[2]}) simpleGrading (1 1 1));\nedges ();\nboundary (sym {{ type symmetryPlane; faces ((0 3 2 1)); }} bg {{ type patch; faces ((4 5 6 7) (0 1 5 4) (1 2 6 5) (2 3 7 6) (3 0 4 7)); }});\n")
    def bx(a, b): return "min (%g %g %g); max (%g %g %g);" % tuple(np.r_[a, b] * m)
    r = o["d"] / 2; reg = [("hdr", "box", bx((-5, -R - 1, -1), (X + 5, R + 1, R + 1)), 1)] + [(f"p{i}", "box", bx((x - 1.6 * r, yb - 1.0 * o["d"], -1), (x + 1.6 * r, -R + .35 * o["d"], 1.6 * r)), 3 if o["d"] < 5.5 else 2) for i, x in enumerate(xp)]
    w(c, "system/surfaceFeatureExtractDict", "fluid.stl { extractionMethod extractFromSurface; includedAngle 150; writeObj no; }\n")
    w(c, "system/snappyHexMeshDict", "castellatedMesh true; snap true; addLayers false;\ngeometry { fluid.stl { type triSurfaceMesh; name fluid; } " + " ".join(f"{a} {{ type searchableBox; {q} }}" for a, _, q, _ in reg) + " }\n"
      "castellatedMeshControls { maxLocalCells 4000000; maxGlobalCells 4000000; minRefinementCells 0; nCellsBetweenLevels 2; maxLoadUnbalance 0.1; features ( { file \"fluid.eMesh\"; level 1; } );\n refinementSurfaces { fluid { level (0 0); regions { walls { level (0 0); patchInfo { type wall; } } inlet { level (1 1); patchInfo { type patch; } } outlet { level (0 0); patchInfo { type patch; } } } } }\n resolveFeatureAngle 30; refinementRegions { "
      + " ".join(f"{a} {{ mode inside; levels ((1e15 {l})); }}" for a, _, _, l in reg) + f" }} locationInMesh ({(o['up'] / 2) * m} {.13e-3} {1.31e-3}); allowFreeStandingZoneFaces true; }}\n"
      "snapControls { nSmoothPatch 3; tolerance 2.0; nSolveIter 60; nRelaxIter 5; nFeatureSnapIter 12; implicitFeatureSnap false; explicitFeatureSnap true; multiRegionFeatureSnap false; }\naddLayersControls { relativeSizes true; layers { } expansionRatio 1.2; finalLayerThickness 0.3; minThickness 0.1; nGrow 0; featureAngle 60; nRelaxIter 3; nSmoothSurfaceNormals 1; nSmoothNormals 3; nSmoothThickness 10; maxFaceThicknessRatio 0.5; maxThicknessToMedialRatio 0.3; minMedianAxisAngle 90; nBufferCellsNoExtrude 0; nLayerIter 50; }\n"
      "meshQualityControls { maxNonOrtho 65; maxBoundarySkewness 20; maxInternalSkewness 4; maxConcave 80; minVol 1e-16; minTetQuality 1e-15; minArea -1; minTwist 0.02; minDeterminant 0.001; minFaceWeight 0.05; minVolRatio 0.01; minTriangleTwist -1; nSmoothScale 4; errorReduction 0.75; }\nmergeTolerance 1e-6;\n")
    U = o["U"]; k = 1.5 * (.05 * U) ** 2; om = math.sqrt(k) / (.09 ** .25 * .07 * o["D"] * m); cy = "\"(sym|bg)\" { type symmetryPlane; }"
    # inlet: 1/7-power profile set on the inlet faces after meshing
    def fld(n, dim, i, b, cls="volScalarField"): w(c, f"0/{n}", f"dimensions {dim};\ninternalField uniform {i};\nboundaryField {{ {b} \"sym.*\" {{ type symmetryPlane; }} }}\n", cls)
    q = lambda v: f"fluid_inlet {{ type fixedValue; value uniform {v}; }} fluid_outlet {{ type inletOutlet; inletValue uniform {v}; value uniform {v}; }}"
    fld("U", "[0 1 -1 0 0 0 0]", "(0 0 0)", f"fluid_inlet {{ type fixedValue; value uniform ({U} 0 0); }} fluid_outlet {{ type pressureInletOutletVelocity; value uniform (0 0 0); }} fluid_walls {{ type noSlip; }}", "volVectorField")
    fld("p", "[0 2 -2 0 0 0 0]", "0", "fluid_inlet { type zeroGradient; } fluid_outlet { type totalPressure; p0 uniform 0; value uniform 0; } fluid_walls { type zeroGradient; }")
    fld("k", "[0 2 -2 0 0 0 0]", k, q(k) + f" fluid_walls {{ type kqRWallFunction; value uniform {k}; }}"); fld("omega", "[0 0 -1 0 0 0 0]", om, q(om) + f" fluid_walls {{ type omegaWallFunction; value uniform {om}; }}")
    fld("nut", "[0 2 -1 0 0 0 0]", 0, "\"fluid_(inlet|outlet)\" { type calculated; value uniform 0; } fluid_walls { type nutUSpaldingWallFunction; value uniform 0; }")
    w(c, "constant/transportProperties", f"transportModel Newtonian; nu {NU};\n"); w(c, "constant/turbulenceProperties", "simulationType RAS; RAS { RASModel kOmegaSST; turbulence on; printCoeffs off; }\n")
    w(c, "system/controlDict", f"application simpleFoam; startFrom startTime; startTime 0; stopAt endTime; endTime {int(o['it'])}; deltaT 1; writeControl timeStep; writeInterval {int(o['it'] // 3)}; purgeWrite 3; writeFormat ascii; writePrecision 8; writeCompression off; timeFormat general; runTimeModifiable false;\n")
    w(c, "system/fvSchemes", "ddtSchemes { default steadyState; } gradSchemes { default cellLimited Gauss linear 1; } divSchemes { default none; div(phi,U) bounded Gauss linearUpwind grad(U); div(phi,k) bounded Gauss upwind; div(phi,omega) bounded Gauss upwind; div((nuEff*dev2(T(grad(U))))) Gauss linear; } laplacianSchemes { default Gauss linear limited 0.5; } interpolationSchemes { default linear; } snGradSchemes { default limited 0.5; } wallDist { method meshWave; }\n")
    w(c, "system/fvSolution", "solvers { p { solver GAMG; smoother GaussSeidel; tolerance 1e-9; relTol 0.03; minIter 1; } \"(U|k|omega)\" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-10; relTol 0.1; minIter 1; } }\nSIMPLE { nNonOrthogonalCorrectors 0; consistent yes; }\nrelaxationFactors { equations { U 0.8; k 0.6; omega 0.6; } }\n")
    o.update(name=name, xp=xp.tolist(), X=X, yb=yb, k=k, om=om); json.dump(o, open(f"{c}/case.json", "w"), indent=1); return c, o
def profile(c, o):
    """1/7-power inlet profile, scaled so that the volume flow is exactly U * (half pipe area)."""
    import foamio as F; m = F.Mesh(c); b = open(f"{c}/constant/polyMesh/boundary").read(); q = re.search(r"fluid_inlet\s*\{[^}]*?nFaces\s+(\d+);\s*startFace\s+(\d+);", b); n, s = int(q[1]), int(q[2])
    r = np.hypot(m.Cf[s:s + n, 1], m.Cf[s:s + n, 2]) * 1e3; u = (1 - np.minimum(r / (o["D"] / 2), .995)) ** (1 / 7); A = m.magSf[s:s + n]; u *= o["U"] * math.pi * (o["D"] * 1e-3) ** 2 / 8 / (u * A).sum()
    t = open(f"{c}/0/U").read(); L = "nonuniform List<vector> %d (%s)" % (n, " ".join(f"({x:.7g} 0 0)" for x in u)); open(f"{c}/0/U", "w").write(re.sub(r"(fluid_inlet \{ type fixedValue; value )uniform \([^)]*\)", lambda k: k[1] + L, t))
if __name__ == "__main__":
    kw = {k: float(v) for k, v in (a.split("=") for a in sys.argv[2:])}; c, o = make(sys.argv[1], **kw)
    print(sh(c, "blockMesh", "log.block"), sh(c, "surfaceFeatureExtract", "log.feat"), sh(c, "snappyHexMesh -overwrite", "log.snappy"), sh(c, "checkMesh", "log.check"))
    b = open(f"{c}/constant/polyMesh/boundary").read(); print(re.findall(r"^\s+(\w+)\s*\n\s+\{\s*type\s+(\w+);[^}]*?nFaces\s+(\d+)", b, re.M))
    if "mesh" not in sys.argv[1]: profile(c, o); print(sh(c, "simpleFoam", "log.solve"))
