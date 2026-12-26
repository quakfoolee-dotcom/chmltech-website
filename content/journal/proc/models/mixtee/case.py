"""Hot and cold water mixing at a tee: the Vattenfall / OECD-NEA benchmark (NEA/CSNI/R(2011)5). Main pipe 140 mm along x, cold, 9.0 L/s, 19 degC; branch 100 mm
from above (y up), hot, 6.0 L/s, 36 degC. Constant-density liquid without buoyancy (g beta dT D / U^2 is about 0.007 in the mixed stream); rhoSimpleFoam and rhoPimpleFoam carry the temperature as enthalpy.
Usage: python3 case.py <name> model=sst|les h=5.0 dt=0.002 end=... [from=case]"""
import json, math, os, re, shutil, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
DM, DB, QC, QH, TC, TH, NU, BETA, PR = .14, .10, 9.0e-3, 6.0e-3, 19., 36., 9.0e-7, 2.83e-4, 6.0; RHO = 996.6; KEL = 273.15
UC, UH = QC / (math.pi * DM ** 2 / 4), QH / (math.pi * DB ** 2 / 4); X0, X1, YB = -.42, 2.38, .42
def sh(c, cmd, log): return subprocess.run(["bash", "-c", f"source /usr/share/openfoam/etc/bashrc 2>/dev/null; cd {c}; {cmd} > {log} 2>&1"]).returncode
def w(c, rel, t, cls="dictionary"):
    p = f"{c}/{rel}"; os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(f"FoamFile {{ version 2.0; format ascii; class {cls}; object {os.path.basename(rel)}; }}\n{t}")
def mesh(c, h):
    import trimesh as T
    a = T.creation.cylinder(radius=DM / 2, segment=((X0, 0, 0), (X1, 0, 0)), sections=128); b = T.creation.cylinder(radius=DB / 2, segment=((0, 0, 0), (0, YB, 0)), sections=112); s = T.boolean.union([a, b], engine="manifold")
    N, C = s.face_normals, s.triangles_center; lab = np.full(len(N), "walls", object); lab[C[:, 0] < X0 + 1e-6] = "cold"; lab[C[:, 0] > X1 - 1e-6] = "outlet"; lab[C[:, 1] > YB - 1e-6] = "hot"; os.makedirs(f"{c}/constant/triSurface", exist_ok=True)
    with open(f"{c}/constant/triSurface/fluid.stl", "w") as f:
        for q in ("walls", "cold", "hot", "outlet"):
            f.write(f"solid {q}\n"); [f.write("facet normal %g %g %g\nouter loop\n" % tuple(n) + "".join("vertex %.8g %.8g %.8g\n" % tuple(v) for v in t) + "endloop\nendfacet\n") for t, n in zip(s.triangles[lab == q], N[lab == q])]; f.write(f"endsolid {q}\n")
    b0 = np.array([X0 - .4 * h, -DM / 2 - .5 * h, -DM / 2 - .5 * h]); n = np.ceil((np.array([X1, YB, DM / 2]) + .5 * h - b0) / h).astype(int); b1 = b0 + n * h
    v = [(b0[0], b0[1], b0[2]), (b1[0], b0[1], b0[2]), (b1[0], b1[1], b0[2]), (b0[0], b1[1], b0[2])]; v += [(a_, b_, b1[2]) for a_, b_, _ in v]
    w(c, "system/blockMeshDict", "convertToMeters 1;\nvertices (" + " ".join("(%.7g %.7g %.7g)" % q for q in v) + f");\nblocks (hex (0 1 2 3 4 5 6 7) ({n[0]} {n[1]} {n[2]}) simpleGrading (1 1 1));\nedges ();\nboundary (bg {{ type patch; faces ((0 3 2 1) (4 5 6 7) (0 1 5 4) (1 2 6 5) (2 3 7 6) (3 0 4 7)); }});\n")
    w(c, "system/surfaceFeatureExtractDict", "fluid.stl { extractionMethod extractFromSurface; includedAngle 150; writeObj no; }\n")
    w(c, "system/snappyHexMeshDict", "castellatedMesh true; snap true; addLayers true;\ngeometry { fluid.stl { type triSurfaceMesh; name fluid; } }\ncastellatedMeshControls { maxLocalCells 4000000; maxGlobalCells 4000000; minRefinementCells 0; nCellsBetweenLevels 2; maxLoadUnbalance 0.1; features ( { file \"fluid.eMesh\"; level 0; } );\n refinementSurfaces { fluid { level (0 0); regions { walls { level (0 0); patchInfo { type wall; } } cold { level (0 0); patchInfo { type patch; } } hot { level (0 0); patchInfo { type patch; } } outlet { level (0 0); patchInfo { type patch; } } } } } resolveFeatureAngle 30; refinementRegions { } locationInMesh (0.1013 0.0011 0.0017); allowFreeStandingZoneFaces true; }\n"
      "snapControls { nSmoothPatch 3; tolerance 2.0; nSolveIter 60; nRelaxIter 5; nFeatureSnapIter 12; implicitFeatureSnap false; explicitFeatureSnap true; multiRegionFeatureSnap false; }\naddLayersControls { relativeSizes false; layers { fluid_walls { nSurfaceLayers 2; } } expansionRatio 1.2; finalLayerThickness 0.0022; minThickness 0.0006; nGrow 0; featureAngle 80; nRelaxIter 5; nSmoothSurfaceNormals 1; nSmoothNormals 3; nSmoothThickness 10; maxFaceThicknessRatio 0.5; maxThicknessToMedialRatio 0.5; minMedianAxisAngle 90; nBufferCellsNoExtrude 0; nLayerIter 50; }\n"
      "meshQualityControls { maxNonOrtho 65; maxBoundarySkewness 20; maxInternalSkewness 4; maxConcave 80; minVol 1e-16; minTetQuality 1e-15; minArea -1; minTwist 0.02; minDeterminant 0.001; minFaceWeight 0.05; minVolRatio 0.01; minTriangleTwist -1; nSmoothScale 4; errorReduction 0.75; }\nmergeTolerance 1e-6;\n")
def dicts(c, model, dt, end, wint):
    steady = model == "sst"; app = "rhoSimpleFoam" if steady else "rhoPimpleFoam"
    w(c, "system/controlDict", f"application {app}; startFrom latestTime; startTime 0; stopAt endTime; endTime {end}; deltaT {1 if steady else dt}; writeControl {'timeStep' if steady else 'runTime'}; writeInterval {wint}; purgeWrite 0; writeFormat ascii; writePrecision 7; writeCompression off; timeFormat general; timePrecision 7; runTimeModifiable true;\n")
    dd = "steadyState" if steady else ("backward" if model == "les" else "Euler"); b = "bounded " if steady else ""; cu = "linearUpwind grad(U)" if steady else ("LUST grad(U)" if model == "les" else "linearUpwind grad(U)"); ct = "limitedLinear 1"
    w(c, "system/fvSchemes", f"ddtSchemes {{ default {dd}; }} gradSchemes {{ default Gauss linear; }} divSchemes {{ default none; div(phi,U) {b}Gauss {cu}; div(phi,h) {b}Gauss {ct}; div(phi,K) {b}Gauss linear; div(phi,Ekp) {b}Gauss linear; div(phid,p) Gauss upwind; div(phi,k) {b}Gauss upwind; div(phi,omega) {b}Gauss upwind; div(((rho*nuEff)*dev2(T(grad(U))))) Gauss linear; }} laplacianSchemes {{ default Gauss linear limited 0.5; }} interpolationSchemes {{ default linear; }} snGradSchemes {{ default limited 0.5; }} wallDist {{ method meshWave; }}\n")
    w(c, "system/fvSolution", ("solvers { \"rho.*\" { solver diagonal; } \"p(Final)?\" { solver GAMG; smoother DICGaussSeidel; tolerance 1e-3; relTol 0.02; } \"h.*\" { solver PBiCGStab; preconditioner DILU; tolerance 1e-12; relTol 1e-6; } \"(U|k|omega).*\" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-9; relTol 0.01; } }\n") + ("SIMPLE { transonic no; rhoMin 0.1; rhoMax 1e4; nNonOrthogonalCorrectors 0; pRefCell 0; pRefValue 1e5; } relaxationFactors { fields { p 0.3; rho 1; } equations { U 0.6; h 0.9; \"(k|omega)\" 0.6; } }\n" if steady else "PIMPLE { momentumPredictor yes; nOuterCorrectors 1; nCorrectors 2; nNonOrthogonalCorrectors 0; pRefCell 0; pRefValue 1e5; } relaxationFactors { equations { \".*\" 1; } }\n"))
    w(c, "constant/turbulenceProperties", "simulationType LES; LES { LESModel WALE; turbulence on; printCoeffs off; delta cubeRootVol; cubeRootVolCoeffs { deltaCoeff 1; } }\n" if model == "les" else "simulationType RAS; RAS { RASModel kOmegaSST; turbulence on; printCoeffs off; }\n")
    w(c, "constant/thermophysicalProperties", f"thermoType {{ type heRhoThermo; mixture pureMixture; transport const; thermo hConst; equationOfState rhoConst; specie specie; energy sensibleEnthalpy; }}\nmixture {{ specie {{ molWeight 18; }} equationOfState {{ rho {RHO}; }} thermodynamics {{ Cp 4180; Hf 0; }} transport {{ mu {NU * RHO}; Pr {PR}; }} }}\ndpdt no;\n")
def fields(c):
    """Power-law inlet profiles with the measured centreline/bulk ratios: 1.17 cold (n = 9), 1.11 hot (n = 14). No inlet fluctuations."""
    import foamio as F; m = F.Mesh(c); k, kh = 1.5 * (.04 * UC) ** 2, 1.5 * (.04 * UH) ** 2; om, omh = math.sqrt(k) / (.548 * .07 * DM), math.sqrt(kh) / (.548 * .07 * DB); u = {}
    for p, n, D, U, ax in (("fluid_cold", 9, DM, UC, 0), ("fluid_hot", 14, DB, UH, 1)):
        i = m.patch(p); r = np.hypot(m.Cf[i][:, 2], m.Cf[i][:, 1] if ax == 0 else m.Cf[i][:, 0]); v = (1 - np.minimum(2 * r / D, .99)) ** (1 / n); A = m.magSf[i]; v *= U * math.pi * D * D / 4 / (v * A).sum(); u[p] = "nonuniform List<vector> %d (%s)" % (len(v), " ".join(f"({x:.6g} 0 0)" if ax == 0 else f"(0 {-x:.6g} 0)" for x in v))
    def fld(n, dim, i, co, ho, wa, out, cls="volScalarField"): w(c, f"0/{n}", f"dimensions {dim};\ninternalField uniform {i};\nboundaryField {{ fluid_cold {{ {co} }} fluid_hot {{ {ho} }} fluid_walls {{ {wa} }} fluid_outlet {{ {out} }} bg {{ type zeroGradient; }} }}\n", cls)
    fv = lambda v: f"type fixedValue; value {v if 'List' in str(v) else 'uniform ' + str(v)};"; io = lambda v: f"type inletOutlet; inletValue uniform {v}; value uniform {v};"; cal = "type calculated; value uniform 0;"; calp = "type calculated; value uniform 1e5;"
    fld("U", "[0 1 -1 0 0 0 0]", "(0 0 0)", fv(u["fluid_cold"]), fv(u["fluid_hot"]), "type noSlip;", "type inletOutlet; inletValue uniform (0 0 0); value uniform (0 0 0);", "volVectorField"); zg = "type zeroGradient;"
    fld("p", "[1 -1 -2 0 0 0 0]", "1e5", zg, zg, zg, fv("1e5")); fld("T", "[0 0 0 1 0 0 0]", TC + KEL, fv(TC + KEL), fv(TH + KEL), "type zeroGradient;", io(TC + KEL))
    fld("k", "[0 2 -2 0 0 0 0]", k, fv(k), fv(kh), f"type kqRWallFunction; value uniform {k};", io(k)); fld("omega", "[0 0 -1 0 0 0 0]", om, fv(om), fv(omh), f"type omegaWallFunction; value uniform {om};", io(om)); fld("nut", "[0 2 -1 0 0 0 0]", 0, cal, cal, "type nutUSpaldingWallFunction; value uniform 0;", cal); fld("alphat", "[1 -1 -1 0 0 0 0]", 0, cal, cal, "type compressible::alphatWallFunction; Prt 0.85; value uniform 0;", cal)
def make(name, model="sst", h=5.0, dt=.002, end=500, src=None, wint=250):
    c = f"{HERE}/cases/{name}"; shutil.rmtree(c, ignore_errors=True); os.makedirs(c); dicts(c, model, dt, end, wint)
    if src: shutil.copytree(f"{HERE}/cases/{src}/constant/polyMesh", f"{c}/constant/polyMesh"); fields(c)
    else: mesh(c, h * 1e-3); print(sh(c, "blockMesh", "log.block"), sh(c, "surfaceFeatureExtract", "log.feat"), sh(c, "snappyHexMesh -overwrite", "log.snappy"), sh(c, "checkMesh", "log.check")); fields(c)
    if src:
        s = f"{HERE}/cases/{src}"; T = sorted((x for x in os.listdir(s) if re.fullmatch(r"[\d.]+", x)), key=float)[-1]
        for n in [q for q in ("U", "p", "T", "k", "omega", "nut", "alphat") if os.path.exists(f"{s}/{T}/{q}")]:
            a = open(f"{s}/{T}/{n}").read(); i = a.index("internalField"); b = open(f"{c}/0/{n}").read(); open(f"{c}/0/{n}", "w").write(b[:b.index("internalField")] + a[i:a.index("boundaryField", i)] + b[b.index("boundaryField"):])
    json.dump(dict(name=name, model=model, h=h, dt=dt, src=src), open(f"{c}/case.json", "w")); return c
if __name__ == "__main__":
    kw = {}
    for a in sys.argv[2:]: k, v = a.split("="); k = {"from": "src"}.get(k, k); kw[k] = v if k in ("model", "src") else float(v)
    make(sys.argv[1], **kw)
