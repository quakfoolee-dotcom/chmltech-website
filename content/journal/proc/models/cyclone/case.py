"""Write a cyclone case for pimpleFoam (air 1.2 kg/m3, 1.807e-5 Pa s).
Usage: python3 case.py <name> model=ke|sst|rsm|sas|les f=0.75 U=16.1 dt=2e-4 end=1.0 [from=<other case>] [avg=<start of averaging>]"""
import os, re, shutil, sys, json, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mesh as M
RHO, MU = 1.2, 1.807e-5
def w(c, rel, t, cls="dictionary"):
    p = f"{c}/{rel}"; os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(f"FoamFile {{ version 2.0; format ascii; class {cls}; object {os.path.basename(rel)}; }}\n{t}")
RAS = dict(ke="realizableKE", sst="kOmegaSST", lrr="LRR", ssg="SSG")
def make(name, model="lrr", f=.75, U=16.1, dt=2e-4, end=1., src=None, nout=1, wint=.1, conv="limitedLinearV 1", purge=0, np_=1, duct=1, rlin=1):
    c = f"{HERE}/cases/{name}"; shutil.rmtree(c, ignore_errors=True); os.makedirs(c); n = M.build(c, f, bool(duct)); k = 1.5 * (.1 * U) ** 2; L = .07 * 2 * .5 * .2 / .7 * M.D; eps = .09 ** .75 * k ** 1.5 / L; om = math.sqrt(k) / (.09 ** .25 * L); nut = .09 * k * k / eps
    def fld(nm, dim, i, inl, wall, cls="volScalarField", out=None): w(c, f"0/{nm}", f"dimensions {dim};\ninternalField uniform {i};\nboundaryField {{ inlet {{ {inl} }} outlet {{ {out or f'type inletOutlet; inletValue uniform {i}; value uniform {i};'} }} \"(walls|finder)\" {{ {wall} }} }}\n", cls)
    fv = lambda v: f"type fixedValue; value uniform {v};"
    fld("U", "[0 1 -1 0 0 0 0]", "(0 0 0)", fv(f"({U} 0 0)"), "type noSlip;", "volVectorField"); fld("p", "[0 2 -2 0 0 0 0]", 0, "type zeroGradient;", "type zeroGradient;", out="type fixedValue; value uniform 0;")
    fld("k", "[0 2 -2 0 0 0 0]", k, fv(k), f"type kqRWallFunction; value uniform {k};"); fld("epsilon", "[0 2 -3 0 0 0 0]", eps, fv(eps), f"type epsilonWallFunction; value uniform {eps};"); fld("omega", "[0 0 -1 0 0 0 0]", om, fv(om), f"type omegaWallFunction; value uniform {om};")
    r = 2 / 3 * k; fld("R", "[0 2 -2 0 0 0 0]", f"({r} 0 0 {r} 0 {r})", fv(f"({r} 0 0 {r} 0 {r})"), f"type kqRWallFunction; value uniform ({r} 0 0 {r} 0 {r});", "volSymmTensorField")
    fld("nut", "[0 2 -1 0 0 0 0]", 0, "type calculated; value uniform 0;", "type nutUSpaldingWallFunction; value uniform 0;" if model in ("sst", "les", "sas") else "type nutkWallFunction; value uniform 0;", out="type calculated; value uniform 0;")
    w(c, "constant/transportProperties", f"transportModel Newtonian; nu {MU / RHO};\n")
    t = f"simulationType RAS; RAS {{ RASModel {RAS[model]}; turbulence on; printCoeffs off; }}\n" if model in RAS else dict(sas="simulationType RAS; RAS { RASModel kOmegaSSTSAS; turbulence on; printCoeffs off; delta cubeRootVol; cubeRootVolCoeffs { deltaCoeff 1; } }\n", les="simulationType LES; LES { LESModel WALE; turbulence on; printCoeffs off; delta cubeRootVol; cubeRootVolCoeffs { deltaCoeff 1; } }\n")[model]
    w(c, "constant/turbulenceProperties", t)
    w(c, "system/controlDict", f"application pimpleFoam; startFrom latestTime; startTime 0; stopAt endTime; endTime {end}; deltaT {dt}; writeControl runTime; writeInterval {wint}; purgeWrite {purge}; writeFormat ascii; writePrecision 7; writeCompression off; timeFormat general; timePrecision 6; runTimeModifiable true;\n")
    cs = {"les": "LUST grad(U)", "sas": "limitedLinearV 1"}.get(model, conv)
    w(c, "system/fvSchemes", f"ddtSchemes {{ default {'backward' if model in ('les',) else 'Euler'}; }} gradSchemes {{ default Gauss linear; }} divSchemes {{ default none; div(phi,U) Gauss {cs}; div(phi,k) Gauss upwind; div(phi,epsilon) Gauss upwind; div(phi,omega) Gauss upwind; div(phi,R) Gauss {'limitedLinear 1' if rlin else 'upwind'}; div(R) Gauss linear; div((nuEff*dev2(T(grad(U))))) Gauss linear; div((nu*dev2(T(grad(U))))) Gauss linear; }} laplacianSchemes {{ default Gauss linear limited 0.33; }} interpolationSchemes {{ default linear; }} snGradSchemes {{ default limited 0.33; }} wallDist {{ method meshWave; }}\n")
    w(c, "system/fvSolution", f"solvers {{ \"(p|pFinal)\" {{ solver GAMG; smoother DICGaussSeidel; tolerance 1e-5; relTol 0.02; }} \"(U|k|epsilon|omega|R)(Final)?\" {{ solver smoothSolver; smoother symGaussSeidel; tolerance 1e-7; relTol 0.01; }} }}\nPIMPLE {{ nOuterCorrectors {nout}; nCorrectors 2; nNonOrthogonalCorrectors {1 if duct else 0}; }}\nrelaxationFactors {{ equations {{ \".*\" 1; }} }}\n")
    w(c, "system/decomposeParDict", f"numberOfSubdomains {np_}; method simple; simpleCoeffs {{ n (1 1 {np_}); delta 0.001; }}\n")
    if src:   # start from another case's last field
        s = f"{HERE}/cases/{src}"; T = sorted((x for x in os.listdir(s) if re.fullmatch(r"[\d.]+", x)), key=float)[-1]
        for n_ in ("U", "p", "k", "epsilon", "omega", "R", "nut"):
            if os.path.exists(f"{s}/{T}/{n_}"):
                a = open(f"{s}/{T}/{n_}").read(); i = a.index("internalField"); b = open(f"{c}/0/{n_}").read(); j = b.index("internalField"); open(f"{c}/0/{n_}", "w").write(b[:j] + a[i:a.index("boundaryField", i)] + b[b.index("boundaryField"):])
    json.dump(dict(name=name, model=model, f=f, U=U, dt=dt, end=end, cells=n, duct=int(duct), src=src, conv=cs), open(f"{c}/case.json", "w")); return c
if __name__ == "__main__":
    kw = {}
    for a in sys.argv[2:]:
        k, v = a.split("="); k = {"from": "src"}.get(k, k)
        kw[k] = v if k in ("model", "src", "conv") else (int(v) if k in ("nout", "purge", "np_", "duct", "rlin") else float(v))
    make(sys.argv[1], **kw)
