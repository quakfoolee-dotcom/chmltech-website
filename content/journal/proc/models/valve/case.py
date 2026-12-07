"""Write an OpenFOAM v1912 case for the orifice or the globe valve trim (Chmltech Online Journal, Vol. 106, Issue 34).

Single-phase (solver simple): steady incompressible RANS, simpleFoam, k-omega SST with wall functions, water at 20 degC,
uniform inlet velocity at the pipe Reynolds number 1e5, fixed static pressure at the outlet. The pressure field scales
with the square of the velocity, so one run gives the flow coefficient, the pressure recovery and the minimum-pressure
point for any flow in the turbulent range.
Cavitating (solver cav): interPhaseChangeFoam, homogeneous water-vapour mixture with the Schnerr-Sauer mass transfer
model, k-omega SST, fixed absolute static pressure p1 at the inlet and p2 at the outlet; started from the single-phase
solution scaled to the pressure drop.

Usage: python3 case.py simple <orifice|trim> <c|m|f> [lift]
       python3 case.py cav <orifice|trim> <c|m|f> <p1_kPa> <p2_kPa> [lift]
"""
import json, math, os, shutil, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import valve as Vv, meshes as M

LEVELS = {"c": 2 ** -0.5, "m": 1.0, "f": 2 ** 0.5}
HDR = "FoamFile {{ version 2.0; format ascii; class {cls}; object {obj}; }}\n"
I_TURB = 0.05


def w(case, rel, text, cls="dictionary"):
    p = os.path.join(case, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(HDR.format(cls=cls, obj=os.path.basename(rel)) + text)


def turb_inlet():
    k = 1.5 * (I_TURB * Vv.U_PIPE) ** 2
    om = math.sqrt(k) / (0.09 ** 0.25 * 0.07 * Vv.D)
    return k, om


def field(case, name, dim, internal, bcs, cls="volScalarField"):
    b = "\n".join(f"    {p} {{ {v} }}" for p, v in bcs.items())
    w(case, f"0.orig/{name}", f"dimensions {dim};\ninternalField {internal};\nboundaryField\n{{\n{b}\n    \"(front|back)\" {{ type wedge; }}\n    axis {{ type empty; }}\n}}\n", cls)


def common(case, kind, level, lift):
    bm, info = M.blockmesh(kind, LEVELS[level], lift)
    w(case, "system/blockMeshDict", bm.split("\n", 1)[1])
    w(case, "constant/turbulenceProperties", "simulationType RAS;\nRAS { RASModel kOmegaSST; turbulence on; printCoeffs off; }\n")
    return info


def pipe(level):
    """Fully developed pipe flow at the line Reynolds number: a one-cell-long periodic wedge with the orifice mesh's radial
    cells, driven by meanVelocityForce to the line's bulk velocity. Its profile is the orifice's developed inlet."""
    case = os.path.join(HERE, "cases", f"pipe_{level}")
    if os.path.exists(case): shutil.rmtree(case)
    bm, info = M.blockmesh("pipe", LEVELS[level])
    bm = bm.split("\n", 1)[1].replace("inlet { type patch;", "inlet { type cyclic; neighbourPatch outlet;").replace(
        "outlet { type patch;", "outlet { type cyclic; neighbourPatch inlet;")
    w(case, "system/blockMeshDict", bm)
    w(case, "constant/turbulenceProperties", "simulationType RAS;\nRAS { RASModel kOmegaSST; turbulence on; printCoeffs off; }\n")
    k, om = turb_inlet(); U = Vv.U_PIPE
    cyc = "type cyclic;"
    field(case, "U", "[0 1 -1 0 0 0 0]", f"uniform ({U} 0 0)", dict(inlet=cyc, outlet=cyc, walls="type noSlip;"), "volVectorField")
    field(case, "p", "[0 2 -2 0 0 0 0]", "uniform 0", dict(inlet=cyc, outlet=cyc, walls="type zeroGradient;"))
    field(case, "k", "[0 2 -2 0 0 0 0]", f"uniform {k}", dict(inlet=cyc, outlet=cyc, walls=f"type kqRWallFunction; value uniform {k};"))
    field(case, "omega", "[0 0 -1 0 0 0 0]", f"uniform {om}", dict(inlet=cyc, outlet=cyc, walls=f"type omegaWallFunction; value uniform {om};"))
    field(case, "nut", "[0 2 -1 0 0 0 0]", "uniform 0", dict(inlet=cyc, outlet=cyc, walls="type nutkWallFunction; value uniform 0;"))
    w(case, "constant/transportProperties", f"transportModel Newtonian;\nnu {Vv.NU};\n")
    w(case, "constant/fvOptions", f"momentumSource {{ type meanVelocityForce; active yes; selectionMode all; fields (U); Ubar ({U} 0 0); }}\n")
    for f in ("fvSchemes", "fvSolution"):                  # the orifice runs' schemes and solvers
        shutil.copy(os.path.join(HERE, "cases", "orifice_c", "system", f), os.path.join(case, "system", f))
    fs = os.path.join(case, "system", "fvSolution"); t_ = open(fs).read()
    open(fs, "w").write(t_.replace("SIMPLE { ", "SIMPLE { pRefCell 0; pRefValue 0; "))
    w(case, "system/controlDict", "application simpleFoam;\nstartFrom latestTime;\nstartTime 0;\nstopAt endTime;\nendTime 6000;\n"
      "deltaT 1;\nwriteControl timeStep;\nwriteInterval 1000;\npurgeWrite 1;\nwriteFormat ascii;\nwritePrecision 10;\n"
      "writeCompression off;\ntimeFormat general;\ntimePrecision 8;\nrunTimeModifiable false;\n")
    os.makedirs(os.path.join(case, "0"), exist_ok=True)
    for f in os.listdir(os.path.join(case, "0.orig")): shutil.copy(os.path.join(case, "0.orig", f), os.path.join(case, "0", f))
    return case, info


def developed_profile(level):
    """Radial profiles of U, k, omega from the converged pipe precursor, as functions of r."""
    import foamio as F, post
    case = os.path.join(HERE, "cases", f"pipe_{level}")
    t = post.latest(case); m = F.Mesh(case)
    U, _ = F.read_field(case, t, "U", m); k, _ = F.read_field(case, t, "k", m); om, _ = F.read_field(case, t, "omega", m)
    r = np.hypot(m.C[:, 1], m.C[:, 2]); o = np.argsort(r)
    return r[o], np.asarray(U)[o, 0], np.asarray(k)[o], np.asarray(om)[o], np.asarray(m.V)[o]


def simple(kind, level, lift="full", inlet="uniform"):
    name = f"{kind}_{lift}_{level}" if kind == "trim" else (f"orificedev_{level}" if inlet == "developed" else f"{kind}_{level}")
    case = os.path.join(HERE, "cases", name)
    if os.path.exists(case): shutil.rmtree(case)
    info = common(case, kind, level, lift)
    k, om = turb_inlet()
    U = Vv.U_PIPE
    field(case, "U", "[0 1 -1 0 0 0 0]", f"uniform ({U} 0 0)", dict(
        inlet=f"type fixedValue; value uniform ({U} 0 0);", outlet="type inletOutlet; inletValue uniform (0 0 0); value uniform (0 0 0);",
        walls="type noSlip;"), "volVectorField")
    field(case, "p", "[0 2 -2 0 0 0 0]", "uniform 0", dict(inlet="type zeroGradient;", outlet="type fixedValue; value uniform 0;", walls="type zeroGradient;"))
    field(case, "k", "[0 2 -2 0 0 0 0]", f"uniform {k}", dict(inlet=f"type fixedValue; value uniform {k};",
          outlet=f"type inletOutlet; inletValue uniform {k}; value uniform {k};", walls=f"type kqRWallFunction; value uniform {k};"))
    field(case, "omega", "[0 0 -1 0 0 0 0]", f"uniform {om}", dict(inlet=f"type fixedValue; value uniform {om};",
          outlet=f"type inletOutlet; inletValue uniform {om}; value uniform {om};", walls=f"type omegaWallFunction; value uniform {om};"))
    field(case, "nut", "[0 2 -1 0 0 0 0]", "uniform 0", dict(inlet="type calculated; value uniform 0;", outlet="type calculated; value uniform 0;",
          walls="type nutkWallFunction; value uniform 0;"))
    if inlet == "developed":
        # Fully developed inlet: the pipe precursor's cell profiles. The precursor has the orifice mesh's radial cells, and
        # blockMesh numbers the inlet faces outward in r, as it numbers the precursor's cells, so the lists match one to one.
        rp, up, kp, op, vp = developed_profile(level)
        up = up * U / (np.sum(up * vp) / np.sum(vp))           # bulk velocity exactly the line's
        ulist = "nonuniform List<vector> %d (\n%s\n)" % (len(up), "\n".join(f"({u:.8g} 0 0)" for u in up))
        klist = "nonuniform List<scalar> %d (\n%s\n)" % (len(kp), "\n".join(f"{v:.8g}" for v in kp))
        olist = "nonuniform List<scalar> %d (\n%s\n)" % (len(op), "\n".join(f"{v:.8g}" for v in op))
        for fname, lst in (("U", ulist), ("k", klist), ("omega", olist)):
            fp = os.path.join(case, "0.orig", fname); t_ = open(fp).read()
            i0 = t_.index("inlet {"); i1 = t_.index("}", i0)
            t_ = t_[:i0] + "inlet { type fixedValue; value " + lst + "; " + t_[i1:]
            open(fp, "w").write(t_)
        info["inlet"] = f"developed (pipe_{level} precursor, {len(up)} faces, U_axis/U_bulk {up[0] / U:.3f})"
    w(case, "constant/transportProperties", f"transportModel Newtonian;\nnu {Vv.NU};\n")
    w(case, "system/controlDict", "application simpleFoam;\nstartFrom latestTime;\nstartTime 0;\nstopAt endTime;\nendTime 500;\n"
      "deltaT 1;\nwriteControl timeStep;\nwriteInterval 500;\npurgeWrite 1;\nwriteFormat ascii;\nwritePrecision 10;\n"
      "writeCompression off;\ntimeFormat general;\ntimePrecision 8;\nrunTimeModifiable false;\n")
    w(case, "system/fvSchemes", "ddtSchemes { default steadyState; }\ngradSchemes { default Gauss linear; grad(U) cellLimited Gauss linear 1; }\n"
      "divSchemes { default none; div(phi,U) bounded Gauss linearUpwind grad(U); div(phi,k) bounded Gauss limitedLinear 1;\n"
      " div(phi,omega) bounded Gauss limitedLinear 1; div((nuEff*dev2(T(grad(U))))) Gauss linear; }\n"
      "laplacianSchemes { default Gauss linear corrected; }\ninterpolationSchemes { default linear; }\nsnGradSchemes { default corrected; }\n"
      "wallDist { method meshWave; }\n")
    w(case, "system/fvSolution", "solvers {\n p { solver GAMG; smoother GaussSeidel; tolerance 1e-9; relTol 0.01; minIter 1; }\n"
      " \"(U|k|omega)\" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-10; relTol 0.1; minIter 1; }\n}\n"
      "SIMPLE { nNonOrthogonalCorrectors 1; consistent no; residualControl { } }\n"
      "relaxationFactors { equations { U 0.7; k 0.5; omega 0.5; } fields { p 0.3; } }\n")
    meta = dict(name=name, solver="simple", kind=kind, level=level, lift=lift if kind == "trim" else None, U_in=U, rho=Vv.RHO,
                nu=Vv.NU, **info)
    json.dump(meta, open(os.path.join(case, "case.json"), "w"), indent=1)
    return case


RHO_V, NU_V = 0.01731, 5.60e-4      # saturated vapour at 20 degC: density (IAPWS-95) and kinematic viscosity (9.7e-6 Pa s)


def cav(kind, level, p1_kpa, p2_kpa, lift="full", t_end=0.06, schemes="upwind"):
    """Cavitating case on the same mesh as the single-phase case, started from its solution scaled to p1 - p2.
    schemes="upwind": first-order k and omega convection and an unlimited gradient (the first sweep, cav_*);
    schemes="ll": the single-phase runs' bounded second-order schemes, limitedLinear k and omega and cellLimited grad(U)
    (the revision's matched sweep, cavll_*)."""
    base = f"{kind}_{lift}_{level}" if kind == "trim" else f"{kind}_{level}"
    src = os.path.join(HERE, "cases", base)
    p1, p2 = p1_kpa * 1e3, p2_kpa * 1e3
    name = f"{'cavll' if schemes == 'll' else 'cav'}_{base}_{p1_kpa:g}_{p2_kpa:g}"
    case = os.path.join(HERE, "cases", name)
    if os.path.exists(case): shutil.rmtree(case)
    info = common(case, kind, level, lift)
    shutil.copytree(os.path.join(src, "constant", "polyMesh"), os.path.join(case, "constant", "polyMesh"))
    import post
    t = post.latest(src); meta_s = json.load(open(os.path.join(src, "case.json")))
    r = post.flow(src, t, meta_s)
    s2 = max(0.05, (p1 - p2) / r["dp"])                   # velocity scale squared
    sc = math.sqrt(s2)
    m = post.mesh(src)
    import foamio as F
    U, _ = F.read_field(src, t, "U", m); p, _ = F.read_field(src, t, "p", m)
    k, _ = F.read_field(src, t, "k", m); om, _ = F.read_field(src, t, "omega", m); nut, _ = F.read_field(src, t, "nut", m)
    pa = p2 + (p * Vv.RHO - r["p2"]) * s2                  # absolute pressure, outlet tap at p2
    pa_in = float(np.mean(pa[m.owner[m.patch("inlet")]]))
    pa = np.maximum(pa, Vv.PV)                             # start without tension; the mixture model takes over

    def nonuni(vals, vec=False):
        if vec: body = "\n".join(f"({a:.8g} {b:.8g} {c:.8g})" for a, b, c in vals)
        else: body = "\n".join(f"{v:.8g}" for v in vals)
        return f"nonuniform List<{'vector' if vec else 'scalar'}> {len(vals)}\n(\n{body}\n)"
    ki, oi = turb_inlet()
    field(case, "U", "[0 1 -1 0 0 0 0]", nonuni(U * sc, True), dict(
        inlet="type pressureInletOutletVelocity; value uniform (0 0 0);",
        outlet="type pressureInletOutletVelocity; value uniform (0 0 0);", walls="type noSlip;"), "volVectorField")
    field(case, "p_rgh", "[1 -1 -2 0 0 0 0]", nonuni(pa), dict(
        inlet=f"type fixedValue; value uniform {pa_in};", outlet=f"type fixedValue; value uniform {p2};", walls="type zeroGradient;"))
    field(case, "alpha.water", "[0 0 0 0 0 0 0]", "uniform 1", dict(inlet="type fixedValue; value uniform 1;",
          outlet="type inletOutlet; inletValue uniform 1; value uniform 1;", walls="type zeroGradient;"))
    field(case, "k", "[0 2 -2 0 0 0 0]", nonuni(k * s2), dict(inlet=f"type fixedValue; value uniform {ki * s2};",
          outlet=f"type inletOutlet; inletValue uniform {ki * s2}; value uniform {ki * s2};", walls=f"type kqRWallFunction; value uniform {ki * s2};"))
    field(case, "omega", "[0 0 -1 0 0 0 0]", nonuni(om * sc), dict(inlet=f"type fixedValue; value uniform {oi * sc};",
          outlet=f"type inletOutlet; inletValue uniform {oi * sc}; value uniform {oi * sc};", walls=f"type omegaWallFunction; value uniform {oi * sc};"))
    field(case, "nut", "[0 2 -1 0 0 0 0]", nonuni(nut * sc), dict(inlet="type calculated; value uniform 0;", outlet="type calculated; value uniform 0;",
          walls="type nutkWallFunction; value uniform 0;"))
    w(case, "constant/g", "dimensions [0 1 -2 0 0 0 0];\nvalue (0 0 0);\n", "uniformDimensionedVectorField")
    w(case, "constant/transportProperties", f"phaseChangeTwoPhaseMixture SchnerrSauer;\npSat {Vv.PV};\nphases (water vapour);\n"
      f"water {{ transportModel Newtonian; nu {Vv.NU}; rho {Vv.RHO}; }}\nvapour {{ transportModel Newtonian; nu {NU_V}; rho {RHO_V}; }}\n"
      "sigma 0.0728;\nSchnerrSauerCoeffs { n 1.6e+13; dNuc 2.0e-06; Cc 1; Cv 1; }\n")
    w(case, "system/controlDict", f"application interPhaseChangeFoam;\nstartFrom latestTime;\nstartTime 0;\nstopAt endTime;\nendTime {t_end};\n"
      "deltaT 1e-7;\nwriteControl adjustableRunTime;\nwriteInterval 0.005;\npurgeWrite 0;\nwriteFormat ascii;\nwritePrecision 10;\n"
      "writeCompression off;\ntimeFormat general;\ntimePrecision 8;\nrunTimeModifiable false;\n"
      "adjustTimeStep yes;\nmaxCo 0.7;\nmaxAlphaCo 0.7;\nmaxDeltaT 1e-4;\n")
    gs, ks = (("grad(U) cellLimited Gauss linear 1; ", "Gauss limitedLinear 1") if schemes == "ll" else ("", "Gauss upwind"))
    w(case, "system/fvSchemes", "ddtSchemes { default Euler; }\ngradSchemes { default Gauss linear; " + gs + "}\n"
      "divSchemes { default none; div(rhoPhi,U) Gauss linearUpwind grad(U); div(phi,alpha) Gauss vanLeer; div(phirb,alpha) Gauss linear;\n"
      " div(phi,k) " + ks + "; div(phi,omega) " + ks + "; div(((rho*nuEff)*dev2(T(grad(U))))) Gauss linear; }\n"
      "laplacianSchemes { default Gauss linear corrected; }\ninterpolationSchemes { default linear; }\nsnGradSchemes { default corrected; }\n"
      "wallDist { method meshWave; }\n")
    w(case, "system/fvSolution", "solvers {\n \"alpha.water.*\" { cAlpha 0; nAlphaCorr 2; nAlphaSubCycles 1; MULESCorr yes; nLimiterIter 5;\n"
      "  solver smoothSolver; smoother symGaussSeidel; tolerance 1e-8; relTol 0; maxIter 10; minIter 1; }\n"
      " \"U.*\" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-8; relTol 0; minIter 1; }\n"
      " \"(k|omega).*\" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-8; relTol 0; minIter 1; }\n"
      " \"pcorr.*\" { solver PCG; preconditioner DIC; tolerance 1e-6; relTol 0; }\n"
      " p_rgh { solver GAMG; smoother DIC; tolerance 1e-7; relTol 0.05; minIter 1; }\n"
      " p_rghFinal { solver GAMG; smoother DIC; tolerance 1e-7; relTol 0; minIter 1; }\n}\n"
      "PIMPLE { momentumPredictor no; nOuterCorrectors 1; nCorrectors 3; nNonOrthogonalCorrectors 1; }\n"
      "relaxationFactors { equations { \".*\" 1; } }\n")
    os.makedirs(os.path.join(case, "0"), exist_ok=True)
    for f in os.listdir(os.path.join(case, "0.orig")): shutil.copy(os.path.join(case, "0.orig", f), os.path.join(case, "0", f))
    meta = dict(name=name, solver="cav", kind=kind, level=level, lift=lift if kind == "trim" else None, p1_set=p1, p2_set=p2,
                p_inlet=pa_in, rho=Vv.RHO, rho_v=RHO_V, nu_v=NU_V, start_from=base, t_end=t_end, schemes=schemes, **info)
    json.dump(meta, open(os.path.join(case, "case.json"), "w"), indent=1)
    return case


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "simple": print(simple(a[1], a[2], *(a[3:4] or ["full"])))
    if a[0] == "pipe": print(pipe(a[1]))
    if a[0] == "simpledev": print(simple("orifice", a[1], inlet="developed"))
    if a[0] == "cav": print(cav(a[1], a[2], float(a[3]), float(a[4]), *(a[5:6] or ["full"])))
    if a[0] == "cavll": print(cav(a[1], a[2], float(a[3]), float(a[4]), *(a[5:6] or ["full"]), schemes="ll"))
