"""Write, run and post-process one enclosure case: light gas released in the 2 m3 CEA/Air Liquide enclosure with two vents
(Houssin-Agbomson et al.), rhoReactingBuoyantFoam (OpenFOAM v1912), half domain (symmetry plane through the source).
Usage: python3 case.py name key=value ...   keys: gas(He|H2) Q(NL/min) h(m) ht(m) hb(m) lev model it lts"""
import json, math, os, re, shutil, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foamio as F
W_ = {"He": 4.0026, "H2": 2.01588, "AIR": 28.96}; MU = {"He": 1.96e-5, "H2": 8.8e-6, "AIR": 1.81e-5}; CP = {"He": 5193, "H2": 14300, "AIR": 1006}; PR = {"He": .66, "H2": .69, "AIR": .71}
T0, P0, RG, G = 293.15, 101325.0, 8314.46, 9.81
A, H, WV, DS = 0.96, 2.10, 0.90, 0.0272      # base, height, vent width, source diameter (m)
HD = "FoamFile {{ version 2.0; format ascii; class {c}; object {o}; }}\n"
def w(case, rel, t, c="dictionary"):
    p = os.path.join(case, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(HD.format(c=c, o=os.path.basename(rel)) + t)

def mesh(o):
    s = DS * math.sqrt(math.pi / 4) / 2; f = o["lev"]; x0 = A / 2                     # square source of equal area
    X = [0, x0 - s, x0 + s, A, A + .02, 1.60]; Y = [0, s, WV / 2, A / 2, .80]; Z = sorted({-.30, 0, o["hb"], o["h"], H - o["ht"], H, 2.60})
    if abs(o["h"]) < 1e-9: raise SystemExit("h > 0")
    def cells(a, b, lo, hi=None):       # number of cells and expansion ratio for first/last sizes lo, hi
        L = b - a; hi = hi or lo; m = (hi - lo) / math.log(hi / lo) if hi != lo else lo; return max(1, round(L / m * f)), hi / lo
    nx = [cells(0, X[1], .045, .009), (max(2, round(4 * f)), 1), cells(X[2], A, .009, .045), (max(1, round(f)), 1), cells(X[4], X[5], .025, .08)]
    ny = [(max(1, round(2 * f)), 1), cells(s, WV / 2, .009, .045), (max(1, round(f)), 1), cells(A / 2, .8, .035, .08)]
    nz = []
    for a, b in zip(Z, Z[1:]):
        if b <= 0: nz.append(cells(a, b, .06, .03))
        elif a >= H: nz.append(cells(a, b, .03, .08))
        else: nz.append((max(2, math.ceil((b - a) / .032 * f)), 1))
    vid = {}; V = []
    def v(i, j, k):
        if (i, j, k) not in vid: vid[i, j, k] = len(V); V.append((X[i], Y[j], Z[k]))
        return vid[i, j, k]
    I, J, K = len(X) - 1, len(Y) - 1, len(Z) - 1
    def on(i, j, k):
        if not (0 <= i < I and 0 <= j < J and 0 <= k < K): return False
        z = (Z[k] + Z[k + 1]) / 2
        if i <= 2: return 0 < z < H and j <= 2 and not (i == 1 and j == 0 and z < o["h"])
        if i == 3: return j <= 1 and ((0 < z < o["hb"]) or (H - o["ht"] < z < H))
        return True
    P = {p: [] for p in ("inlet", "open", "walls", "sym")}; bl = []; n = 0
    for i in range(I):
        for j in range(J):
            for k in range(K):
                if not on(i, j, k): continue
                q = [v(i, j, k), v(i + 1, j, k), v(i + 1, j + 1, k), v(i, j + 1, k), v(i, j, k + 1), v(i + 1, j, k + 1), v(i + 1, j + 1, k + 1), v(i, j + 1, k + 1)]
                bl.append(f"hex ({' '.join(map(str, q))}) ({nx[i][0]} {ny[j][0]} {nz[k][0]}) simpleGrading ({nx[i][1]} {ny[j][1]} {nz[k][1]})"); n += nx[i][0] * ny[j][0] * nz[k][0]
                for d, fc in (((-1, 0, 0), (0, 4, 7, 3)), ((1, 0, 0), (1, 2, 6, 5)), ((0, -1, 0), (0, 1, 5, 4)), ((0, 1, 0), (3, 7, 6, 2)), ((0, 0, -1), (0, 3, 2, 1)), ((0, 0, 1), (4, 5, 6, 7))):
                    if on(i + d[0], j + d[1], k + d[2]): continue
                    z = (Z[k] + Z[k + 1]) / 2
                    if d[1] == -1 and j == 0: p = "sym"
                    elif i == 1 and j == 0 and d[2] == -1: p = "inlet"
                    elif i == 4 and (d[0] == 1 or d[1] == 1 or d[2] or (d[0] == -1 and (z > H or z < 0))): p = "open"
                    else: p = "walls"
                    P[p].append(tuple(q[a] for a in fc))
    ty = dict(inlet="patch", open="patch", walls="wall", sym="symmetryPlane")
    return ("scale 1;\nvertices (\n" + "\n".join("(%.8g %.8g %.8g)" % a for a in V) + "\n);\nblocks (\n" + "\n".join(bl) + "\n);\nedges ();\nboundary (\n" +
            "\n".join(f"{p} {{ type {ty[p]}; faces ({' '.join('(' + ' '.join(map(str, a)) + ')' for a in fs)}); }}" for p, fs in P.items()) + "\n);\n"), n

def build(name, **kw):
    o = dict(gas="He", Q=210.0, h=.27, ht=.19, hb=.19, lev=1.0, model="buoyantKEpsilon", it=3000, lts=1, co=.8, dtmax=.5); o.update(kw); g = o["gas"]
    case = os.path.join(HERE, "cases", name); shutil.rmtree(case, ignore_errors=True); m, n = mesh(o); w(case, "system/blockMeshDict", m)
    q = o["Q"] / 60000 * T0 / 273.15; U = q / (math.pi / 4 * DS ** 2); k = 1.5 * (.05 * U) ** 2; e = .09 ** .75 * k ** 1.5 / (.07 * DS); ka, ea = 1e-5, 1e-6
    def fld(nm, dim, val, inl, op, wal, cls="volScalarField"):
        w(case, "0/" + nm, f"dimensions {dim}; internalField uniform {val};\nboundaryField {{ inlet {{ {inl} }} open {{ {op} }} walls {{ {wal} }} sym {{ type symmetryPlane; }} }}\n", cls)
    fx = lambda a: f"type fixedValue; value uniform {a};"; io = lambda a: f"type inletOutlet; inletValue uniform {a}; value uniform {a};"; zg = "type zeroGradient;"; ca = lambda a: f"type calculated; value uniform {a};"
    fld("U", "[0 1 -1 0 0 0 0]", "(0 0 0)", fx(f"(0 0 {U})"), "type pressureInletOutletVelocity; value uniform (0 0 0);", "type noSlip;", "volVectorField")
    fld("p_rgh", "[1 -1 -2 0 0 0 0]", P0, f"type fixedFluxPressure; value uniform {P0};", fx(P0), f"type fixedFluxPressure; value uniform {P0};")
    fld("p", "[1 -1 -2 0 0 0 0]", P0, ca(P0), ca(P0), ca(P0)); fld("T", "[0 0 0 1 0 0 0]", T0, fx(T0), io(T0), zg)
    fld(g, "[0 0 0 0 0 0 0]", 0, fx(1), io(0), zg); fld("AIR", "[0 0 0 0 0 0 0]", 1, fx(0), io(1), zg)
    fld("k", "[0 2 -2 0 0 0 0]", ka, fx(k), io(ka), f"type kqRWallFunction; value uniform {ka};"); fld("epsilon", "[0 2 -3 0 0 0 0]", ea, fx(e), io(ea), f"type epsilonWallFunction; value uniform {ea};")
    fld("nut", "[0 2 -1 0 0 0 0]", 0, ca(0), ca(0), "type nutkWallFunction; value uniform 0;"); fld("alphat", "[1 -1 -1 0 0 0 0]", 0, ca(0), ca(0), "type compressible::alphatWallFunction; Prt 0.85; value uniform 0;")
    w(case, "constant/g", "dimensions [0 1 -2 0 0 0 0]; value (0 0 -9.81);\n", "uniformDimensionedVectorField"); w(case, "constant/hRef", "dimensions [0 1 0 0 0 0 0]; value 2.6;\n", "uniformDimensionedScalarField")
    w(case, "constant/turbulenceProperties", "simulationType laminar;\n" if o["model"] == "laminar" else (f"simulationType LES; LES {{ LESModel {o['model']}; turbulence on; printCoeffs on; delta cubeRootVol; cubeRootVolCoeffs {{ deltaCoeff 1; }} }}\n" if o["model"] in ("WALE", "Smagorinsky", "kEqn") else f"simulationType RAS; RAS {{ RASModel {o['model']}; turbulence on; printCoeffs on; }}\n"))
    w(case, "constant/combustionProperties", "combustionModel none; active no;\n"); w(case, "constant/chemistryProperties", "chemistryType { solver noChemistrySolver; method standard; } chemistry off; initialChemicalTimeStep 1e-7;\n")
    w(case, "constant/thermophysicalProperties", f"thermoType {{ type heRhoThermo; mixture reactingMixture; transport const; thermo hConst; energy sensibleEnthalpy; equationOfState perfectGas; specie specie; }}\ninertSpecie AIR; chemistryReader foamChemistryReader; foamChemistryFile \"<constant>/reactions\"; foamChemistryThermoFile \"<constant>/thermo.gas\";\n")
    w(case, "constant/reactions", f"elements (X); species ({g} AIR); reactions {{ }}\n")
    w(case, "constant/thermo.gas", "\n".join(f"{s} {{ specie {{ molWeight {W_[s]}; }} thermodynamics {{ Cp {CP[s]}; Hf 0; }} transport {{ mu {MU[s]}; Pr {PR[s]}; }} elements {{ X 1; }} }}" for s in (g, "AIR")) + "\n")
    lt = o["lts"]
    w(case, "system/controlDict", (f"application rhoReactingBuoyantFoam; startFrom latestTime; startTime 0; stopAt endTime; endTime {o['it']}; writePrecision 9; writeFormat ascii; timeFormat general; timePrecision 8; runTimeModifiable true; " +
      (f"deltaT 1; writeControl timeStep; writeInterval 500; purgeWrite 5;\n" if lt else f"deltaT 1e-3; adjustTimeStep yes; maxCo {o['co']}; maxDeltaT .05; writeControl adjustableRunTime; writeInterval 5; purgeWrite 0;\n")))
    w(case, "system/fvSchemes", f"ddtSchemes {{ default {'localEuler' if lt else 'Euler'}; }} gradSchemes {{ default Gauss linear; }} divSchemes {{ default none; div(phi,U) Gauss limitedLinearV 1; div(phi,Yi_h) Gauss limitedLinear 1; div(phi,K) Gauss limitedLinear 1; div(phi,k) Gauss limitedLinear 1; div(phi,epsilon) Gauss limitedLinear 1; div(phi,omega) Gauss limitedLinear 1; div(((rho*nuEff)*dev2(T(grad(U))))) Gauss linear; }} laplacianSchemes {{ default Gauss linear orthogonal; }} interpolationSchemes {{ default linear; }} snGradSchemes {{ default orthogonal; }} wallDist {{ method meshWave; }} fluxRequired {{ default no; p_rgh; }}\n")
    w(case, "system/fvSolution", 'solvers { "rho.*" { solver diagonal; } p_rgh { solver GAMG; smoother DIC; tolerance 1e-7; relTol 0.02; minIter 1; } p_rghFinal { $p_rgh; relTol 0.005; } "(U|h|k|epsilon|omega|Yi)" { solver PBiCGStab; preconditioner DILU; tolerance 1e-10; relTol 0.05; minIter 1; } "(U|h|k|epsilon|omega|Yi)Final" { $U; } }\n' +
      f"PIMPLE {{ momentumPredictor yes; nOuterCorrectors 1; nCorrectors 2; nNonOrthogonalCorrectors 0; maxDeltaT {o['dtmax']}; maxCo {o['co']}; alphaTemp 0.2; alphaY 0.2; Yref {{ {g} 0.02; AIR 0.5; }} rDeltaTSmoothingCoeff 0.1; rDeltaTDampingCoeff 1; }}\n" + 'relaxationFactors { equations { ".*" 1; } }\n')
    o.update(cells=n, U=U, name=name); json.dump(o, open(os.path.join(case, "case.json"), "w"), indent=1); return case

def sh(case, cmd, log): return subprocess.run(["bash", "-c", f"source /usr/share/openfoam/etc/bashrc 2>/dev/null; {cmd} > {log} 2>&1"], cwd=case).returncode
if __name__ == "__main__":
    kw = {}
    for a in sys.argv[2:]:
        k, x = a.split("=")
        try: x = float(x)
        except ValueError: pass
        kw[k] = int(x) if k in ("it", "lts") else x
    c = build(sys.argv[1], **kw); print(json.load(open(c + "/case.json"))["cells"], sh(c, "blockMesh", "log.mesh"), sh(c, "rhoReactingBuoyantFoam", "log.solve"))
