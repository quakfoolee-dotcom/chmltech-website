"""Bubble column of Raimundo (2015) as reported by Gemello et al. (2018): 0.4 m diameter, 1.6 m of water, air through a
perforated plate. Euler-Euler, twoPhaseEulerFoam (OpenFOAM v1912), 3D stepped-cylinder mesh. The two energy equations are deliberately
frozen (tolerance 1e6, zero iterations): the flow is isothermal, and solving them made the first steps diverge.
Usage: python3 case.py name key=value ...   keys: U n d lev tend D H0 model lift"""
import json, math, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
HD = "FoamFile {{ version 2.0; format ascii; class {c}; object {o}; }}\n"
G, RL, ML, SIG, T0 = 9.81, 998.2, 1.0e-3, 0.0728, 293.15
def w(case, rel, t, c="dictionary"):
    p = os.path.join(case, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(HD.format(c=c, o=os.path.basename(rel)) + t)
def mesh(o):
    """Round column on a square grid, axis +y: grid columns whose centre lies inside the circle, scaled so the cross-section
    equals pi D2/4. Every cell is orthogonal: on O-grid and mapped meshes this solver diverged within 0.02 s of start-up."""
    R = o["D"] / 2; n = 2 * max(4, round(8 * o["lev"])); nz = round(o["Htot"] / o["H0"] * 2 * round(25 * o["lev"]))
    c = [(i - n / 2 + .5) for i in range(n)]; on = {(i, j) for i in range(n) for j in range(n) if math.hypot(c[i], c[j]) <= n / 2}
    dx = math.sqrt(math.pi * R * R / len(on)); o["dx"] = dx; o["ncol"] = len(on); vid = {}; V = []
    def v(i, j, k):
        if (i, j, k) not in vid: vid[i, j, k] = len(V); V.append(((i - n / 2) * dx, k * o["Htot"], -(j - n / 2) * dx))
        return vid[i, j, k]
    b, bot, top, wal = [], [], [], []
    for i, j in sorted(on):
        q = [v(i, j, 0), v(i + 1, j, 0), v(i + 1, j + 1, 0), v(i, j + 1, 0)]; t = [v(i, j, 1), v(i + 1, j, 1), v(i + 1, j + 1, 1), v(i, j + 1, 1)]
        b.append(f"hex ({' '.join(map(str, q + t))}) (1 1 {nz}) simpleGrading (1 1 1)"); bot.append("(%d %d %d %d)" % (q[0], q[3], q[2], q[1])); top.append("(%d %d %d %d)" % tuple(t))
        for d, (a, e) in (((0, -1), (0, 1)), ((1, 0), (1, 2)), ((0, 1), (2, 3)), ((-1, 0), (3, 0))):
            if (i + d[0], j + d[1]) not in on: wal.append(f"({q[a]} {q[e]} {t[e]} {t[a]})")
    return ("scale 1;\nvertices (\n" + "\n".join("(%.8g %.8g %.8g)" % x for x in V) + "\n);\nblocks (\n" + "\n".join(b) + "\n);\nedges ();\nboundary (\n" +
            f"inlet {{ type patch; faces ({' '.join(bot)}); }}\noutlet {{ type patch; faces ({' '.join(top)}); }}\nwalls {{ type wall; faces ({' '.join(wal)}); }}\n);\n"), len(on) * nz
def build(name, **kw):
    o = dict(U=.09, n=0.0, d=6.5e-3, lev=1.0, tend=60, tavg=20, D=.4, H0=1.6, wring=0, dt=.005, model="mixtureKEpsilon", td=0); o.update(kw); o["Htot"] = 2.24 * o["H0"]
    case = os.path.join(HERE, "cases", name); shutil.rmtree(case, ignore_errors=True); m, nc = mesh(o); w(case, "system/blockMeshDict", m); P = 101325; Ug = o["U"]
    # superficial velocity is quoted at the column's mid-height pressure; the inlet is at the higher bottom pressure
    pb = P + RL * G * o["H0"]; pm = P + .5 * RL * G * o["H0"]; ai = .5; vi = Ug * pm / pb / ai
    io = lambda v, ph: f"type inletOutlet; phi phi.{ph}; inletValue uniform {v}; value uniform {v};"; fx = lambda v: f"type fixedValue; value uniform {v};"; ca = lambda v: f"type calculated; value uniform {v};"
    def fld(nm, dim, val, inl, out, wal, cls="volScalarField"): w(case, "0/" + nm, f"dimensions {dim}; internalField uniform {val};\nboundaryField {{ inlet {{ {inl} }} outlet {{ {out} }} walls {{ {wal} }} }}\n", cls)
    fld("alpha.air", "[0 0 0 0 0 0 0]", 0, fx(ai), io(1, "air"), "type zeroGradient;"); fld("U.air", "[0 1 -1 0 0 0 0]", "(0 0 0)", fx(f"(0 {vi} 0)"), "type pressureInletOutletVelocity; phi phi.air; value uniform (0 0 0);", "type slip;", "volVectorField")
    fld("U.water", "[0 1 -1 0 0 0 0]", "(0 0 0)", fx("(0 0 0)"), "type pressureInletOutletVelocity; phi phi.water; value uniform (0 0 0);", "type noSlip;", "volVectorField")
    fld("p_rgh", "[1 -1 -2 0 0 0 0]", P, f"type fixedFluxPressure; value uniform {P};", f"type prghPressure; p uniform {P}; value uniform {P};", f"type fixedFluxPressure; value uniform {P};"); fld("p", "[1 -1 -2 0 0 0 0]", P, ca(P), ca(P), ca(P))
    k, e = 1e-3, 1e-3
    for ph in ("air", "water"):
        fld("T." + ph, "[0 0 0 1 0 0 0]", T0, fx(T0), io(T0, ph), "type zeroGradient;"); fld("k." + ph, "[0 2 -2 0 0 0 0]", k, fx(k), io(k, ph), f"type kqRWallFunction; value uniform {k};"); fld("epsilon." + ph, "[0 2 -3 0 0 0 0]", e, fx(e), io(e, ph), f"type epsilonWallFunction; value uniform {e};")
        fld("nut." + ph, "[0 2 -1 0 0 0 0]", 1e-6, ca(1e-6), ca(1e-6), "type nutkWallFunction; value uniform 0;"); fld("alphat." + ph, "[1 -1 -1 0 0 0 0]", 0, ca(0), ca(0), "type compressible::alphatWallFunction; Prt 0.85; value uniform 0;")
        w(case, "constant/turbulenceProperties." + ph, ("simulationType laminar;\n" if o["model"] == "laminar" else f"simulationType RAS; RAS {{ RASModel {o['model']}; turbulence on; printCoeffs on; }}\n"))
    w(case, "constant/g", f"dimensions [0 1 -2 0 0 0 0]; value (0 -{G} 0);\n", "uniformDimensionedVectorField")
    sw = "type none;" if o["n"] == 0 else f"type Tomiyama; residualAlpha 1e-3; l {(3 - o['n']) / 2};"          # drag multiplier (1 - alpha)^(3 - 2l) = (1 - alpha)^n
    pair = lambda t: f"(air in water) {{ {t} }}"
    w(case, "constant/phaseProperties", f"""phases (air water);
air {{ diameterModel constant; constantCoeffs {{ d {o['d']}; }} residualAlpha 1e-4; }}
water {{ diameterModel constant; constantCoeffs {{ d 1e-3; }} residualAlpha 1e-4; }}
blending {{ default {{ type linear; maxFullyDispersedAlpha.air 0.5; maxPartlyDispersedAlpha.air 0.8; maxFullyDispersedAlpha.water 0.2; maxPartlyDispersedAlpha.water 0.5; }} }}
sigma ( (air and water) {SIG} );
aspectRatio ( (air in water) {{ type constant; E0 1.0; }} (water in air) {{ type constant; E0 1.0; }} );
drag ( (air in water) {{ type TomiyamaCorrelated; A 24; residualRe 1e-3; swarmCorrection {{ {sw} }} }} (water in air) {{ type SchillerNaumann; residualRe 1e-3; swarmCorrection {{ type none; }} }} (air and water) {{ type segregated; m 0.5; n 8; swarmCorrection {{ type none; }} }} );
virtualMass ( (air in water) {{ type constantCoefficient; Cvm 0.5; }} (water in air) {{ type constantCoefficient; Cvm 0.5; }} );
heatTransfer ( (air in water) {{ type RanzMarshall; residualAlpha 1e-4; }} (water in air) {{ type RanzMarshall; residualAlpha 1e-4; }} );
phaseTransfer ( );
lift ( );
wallLubrication ( );
turbulentDispersion ( {"(air in water) { type Burns; sigma 0.9; residualAlpha 1e-3; Ctd 1.0; }" if o['td'] else ""} );
pMin 10000;
""")
    w(case, "constant/thermophysicalProperties.air", "thermoType { type heRhoThermo; mixture pureMixture; transport const; thermo hConst; equationOfState perfectGas; specie specie; energy sensibleInternalEnergy; } mixture { specie { molWeight 28.96; } thermodynamics { Cp 1007; Hf 0; } transport { mu 1.82e-5; Pr 0.7; } }\n")
    w(case, "constant/thermophysicalProperties.water", f"thermoType {{ type heRhoThermo; mixture pureMixture; transport const; thermo eConst; equationOfState perfectFluid; specie specie; energy sensibleInternalEnergy; }} mixture {{ specie {{ molWeight 18; }} equationOfState {{ R 3000; rho0 {RL - P/(3000*T0):.4f}; }} thermodynamics {{ Cv 4195; Hf 0; }} transport {{ mu {ML}; Pr 7; }} }}\n")
    w(case, "system/setFieldsDict", f"defaultFieldValues (volScalarFieldValue alpha.air 1); regions ( boxToCell {{ box (-10 -1 -10) (10 {o['H0']} 10); fieldValues (volScalarFieldValue alpha.air 0 volScalarFieldValue p_rgh {101325 + RL*G*o['H0']:.6g} volScalarFieldValue p {101325 + .5*RL*G*o['H0']:.6g}); }} );\n")
    w(case, "system/controlDict", f"application twoPhaseEulerFoam; startFrom latestTime; startTime 0; stopAt endTime; endTime {o['tend']}; deltaT {o['dt']/5}; adjustTimeStep yes; maxCo 0.6; maxDeltaT {o['dt']}; writeControl adjustableRunTime; writeInterval 0.5; purgeWrite {round((o['tend']-o['tavg'])*2)}; writeFormat ascii; writePrecision 7; timeFormat general; timePrecision 8; runTimeModifiable true;\n")
    w(case, "system/fvSchemes", 'ddtSchemes { default Euler; } gradSchemes { default Gauss linear; } divSchemes { default none; div(phi,alpha.air) Gauss vanLeer; div(phir,alpha.air) Gauss vanLeer; "div\\(alphaRhoPhi.*,U.*\\)" Gauss limitedLinearV 1; "div\\(phi.*,U.*\\)" Gauss limitedLinearV 1; "div\\(alphaRhoPhi.*,(h|e).*\\)" Gauss limitedLinear 1; "div\\(alphaRhoPhi.*,K.*\\)" Gauss limitedLinear 1; "div\\(alphaPhi.*,p\\)" Gauss limitedLinear 1; "div\\(alphaRhoPhi.*,(k|epsilon).*\\)" Gauss upwind; "div\\(phim,(k|epsilon)m\\)" Gauss upwind; "div\\(\\(\\(\\(alpha.*\\*thermo:rho.*\\)\\*nuEff.*\\)\\*dev2\\(T\\(grad\\(U.*\\)\\)\\)\\)\\)" Gauss linear; } laplacianSchemes { default Gauss linear limited 0.5; } interpolationSchemes { default linear; } snGradSchemes { default limited 0.5; } wallDist { method meshWave; }\n')
    w(case, "system/fvSolution", 'solvers { alpha.air { nAlphaCorr 1; nAlphaSubCycles 2; } p_rgh { solver GAMG; smoother DIC; tolerance 1e-7; relTol 0.01; minIter 1; } p_rghFinal { $p_rgh; relTol 0; } "U.*" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-6; relTol 0; minIter 1; } "e.*" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e6; relTol 0; minIter 0; maxIter 0; } "(k|epsilon|Theta).*" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-6; relTol 0; minIter 1; } } PIMPLE { nOuterCorrectors 2; nCorrectors 1; nNonOrthogonalCorrectors 0; } relaxationFactors { equations { ".*" 1; } }\n')
    o.update(cells=nc, name=name, U_in=vi, alpha_in=ai); json.dump(o, open(os.path.join(case, "case.json"), "w"), indent=1); return case
def sh(case, cmd, log): return subprocess.run(["bash", "-c", f"source /usr/share/openfoam/etc/bashrc 2>/dev/null; {cmd} > {log} 2>&1"], cwd=case).returncode
if __name__ == "__main__":
    kw = {}
    for a in sys.argv[2:]:
        k, x = a.split("=")
        try: x = float(x)
        except ValueError: pass
        kw[k] = x
    c = build(sys.argv[1], **kw); print(json.load(open(c + "/case.json"))["cells"], sh(c, "blockMesh", "log.mesh"), sh(c, "setFields", "log.set"), sh(c, "twoPhaseEulerFoam", "log.solve"))
