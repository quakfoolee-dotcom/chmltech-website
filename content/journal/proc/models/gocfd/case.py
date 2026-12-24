"""Write an OpenFOAM v1912 SRFSimpleFoam case: unbaffled vessel with a two-arm anchor, solved steady in the frame
that rotates with the anchor (exact for an axisymmetric unbaffled vessel; no frozen-rotor approximation).
Mesh: polar annulus from the shaft to the wall, 36 blocks (3 radial x 3 axial zones x 4 quadrants), arcs.
Anchor arms and bar: internal faces in the planes theta = 0 and 180 deg turned into wall baffles (createBaffles).
Usage: python3 case.py <lab|v10|v100|v1000> <rpm|auto> <mu_Pa_s> <laminar|sst> <level: coarse|medium|fine> [name]"""
import math, os, sys
import geom

LEVELS = {"coarse": 2 / 3, "medium": 1.0, "fine": 1.5}
BASE = dict(nt90=24, nr=(6, 4, 4), nz_lab=(2, 3, 7), nz=(2, 3, 35))   # medium: 96 x 14 x 12/40

HDR = """FoamFile\n{{\n    version     2.0;\n    format      ascii;\n    class       {cls};\n    object      {obj};\n}}\n"""


def w(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(s)


def block_mesh(g, lev):
    f = LEVELS[lev]
    rr = [g["r_shaft"], g["arm_r0"], g["arm_r1"], g["R"]]
    zz = [0.0, g["bar_z0"], g["bar_z1"], g["H"]]
    nr = [max(2, round(n * f)) for n in BASE["nr"]]
    nzb = BASE["nz_lab"] if g["name"] == "lab" else BASE["nz"]
    nz = [max(1, round(n * f)) for n in nzb]
    nt = max(4, round(BASE["nt90"] * f))
    ths = [0, 90, 180, 270]
    verts = []; idx = {}
    for iz, z in enumerate(zz):
        for ir, r in enumerate(rr):
            for it, th in enumerate(ths):
                idx[(iz, ir, it)] = len(verts)
                verts.append((r * math.cos(math.radians(th)), r * math.sin(math.radians(th)), z))
    blocks, edges = [], []
    for iz in range(3):
        for ir in range(3):
            for it in range(4):
                jt = (it + 1) % 4
                v = [idx[(iz, ir, it)], idx[(iz, ir + 1, it)], idx[(iz, ir + 1, jt)], idx[(iz, ir, jt)],
                     idx[(iz + 1, ir, it)], idx[(iz + 1, ir + 1, it)], idx[(iz + 1, ir + 1, jt)], idx[(iz + 1, ir, jt)]]
                blocks.append(f"    hex ({' '.join(map(str, v))}) ({nr[ir]} {nt} {nz[iz]}) simpleGrading (1 1 1)")
    done = set()
    for iz, z in enumerate(zz):
        for ir, r in enumerate(rr):
            for it in range(4):
                jt = (it + 1) % 4; key = (idx[(iz, ir, it)], idx[(iz, ir, jt)])
                if key in done: continue
                done.add(key); tm = math.radians(ths[it] + 45)
                edges.append(f"    arc {key[0]} {key[1]} ({r*math.cos(tm):.9f} {r*math.sin(tm):.9f} {z:.9f})")
    def faces(sel):
        out = []
        for iz in range(3):
            for ir in range(3):
                for it in range(4):
                    jt = (it + 1) % 4
                    if sel == "outer" and ir == 2:
                        out.append((idx[(iz, 3, it)], idx[(iz, 3, jt)], idx[(iz + 1, 3, jt)], idx[(iz + 1, 3, it)]))
                    if sel == "shaft" and ir == 0:
                        out.append((idx[(iz, 0, it)], idx[(iz + 1, 0, it)], idx[(iz + 1, 0, jt)], idx[(iz, 0, jt)]))
                    if sel == "bottom" and iz == 0:
                        out.append((idx[(0, ir, it)], idx[(0, ir, jt)], idx[(0, ir + 1, jt)], idx[(0, ir + 1, it)]))
                    if sel == "top" and iz == 2:
                        out.append((idx[(3, ir, it)], idx[(3, ir + 1, it)], idx[(3, ir + 1, jt)], idx[(3, ir, jt)]))
        return "\n".join("            (" + " ".join(map(str, q)) + ")" for q in out)
    bnd = ""
    for name, typ in (("outer", "wall"), ("bottom", "wall"), ("shaft", "wall"), ("top", "patch")):
        bnd += f"    {name}\n    {{\n        type {typ};\n        faces\n        (\n{faces(name)}\n        );\n    }}\n"
    vs = "\n".join(f"    ({x:.9f} {y:.9f} {z:.9f})" for x, y, z in verts)
    meta = dict(nr=nr, nt=4 * nt, nz=nz, cells=sum(nr) * 4 * nt * sum(nz))
    return (HDR.format(cls="dictionary", obj="blockMeshDict") + "convertToMeters 1;\nvertices\n(\n" + vs + "\n);\nblocks\n(\n"
            + "\n".join(blocks) + "\n);\nedges\n(\n" + "\n".join(edges) + "\n);\nboundary\n(\n" + bnd + ");\n"), meta


def make(vname, rpm, mu, model, lev, name=None):
    g = geom.vessel(vname)
    rpm = geom.speed_rpm(vname) if rpm in ("auto", None) else float(rpm)
    name = name or f"{vname}_{int(round(rpm))}rpm_{int(round(mu*1000))}cP_{model}_{lev}"
    case = os.path.join("cases", name)
    bm, meta = block_mesh(g, lev)
    w(os.path.join(case, "system", "blockMeshDict"), bm)
    w(os.path.join(case, "system", "controlDict"), HDR.format(cls="dictionary", obj="controlDict") + """
application SRFSimpleFoam; startFrom latestTime; startTime 0; stopAt endTime; endTime 100000; deltaT 1;
writeControl timeStep; writeInterval 500; purgeWrite 1; writeFormat ascii; writePrecision 8; writeCompression off;
timeFormat general; timePrecision 6; runTimeModifiable true;
""")
    w(os.path.join(case, "system", "fvSchemes"), HDR.format(cls="dictionary", obj="fvSchemes") + """
ddtSchemes { default steadyState; }
gradSchemes { default Gauss linear; grad(Urel) cellLimited Gauss linear 1; }
divSchemes { default none; div(phi,Urel) bounded Gauss linearUpwindV grad(Urel); div(phi,k) bounded Gauss upwind;
  div(phi,omega) bounded Gauss upwind; div((nuEff*dev2(T(grad(Urel))))) Gauss linear; }
laplacianSchemes { default Gauss linear corrected; }
interpolationSchemes { default linear; }
snGradSchemes { default corrected; }
wallDist { method meshWave; }
""")
    w(os.path.join(case, "system", "fvSolution"), HDR.format(cls="dictionary", obj="fvSolution") + """
solvers {
  p { solver GAMG; smoother GaussSeidel; tolerance 1e-8; relTol 0.05; minIter 1; }
  "(Urel|k|omega)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-9; relTol 0.1; minIter 1; }
}
SIMPLE { nNonOrthogonalCorrectors 0; consistent no; pRefCell 0; pRefValue 0;
  residualControl { p 1e-6; Urel 1e-7; "(k|omega)" 1e-7; } }
relaxationFactors { equations { Urel 0.5; ".*" 0.5; } fields { p 0.3; } }
""")
    w(os.path.join(case, "system", "topoSetDict"), HDR.format(cls="dictionary", obj="topoSetDict") + """
actions ( { name anchorFaces; type faceZoneSet; action new; source setToFaceZone; faceSet anchorFaceSet; } );
""")
    w(os.path.join(case, "system", "createBafflesDict"), HDR.format(cls="dictionary", obj="createBafflesDict") + """
internalFacesOnly true;
baffles { anchor { type faceZone; zoneName anchorFaces;
  patches { master { name anchor; type wall; } slave { name anchor; type wall; } } } }
""")
    w(os.path.join(case, "constant", "SRFProperties"), HDR.format(cls="dictionary", obj="SRFProperties") +
      f"SRFModel rpm;\norigin (0 0 0);\naxis (0 0 1);\nrpmCoeffs {{ rpm {rpm:.6f}; }}\n")
    w(os.path.join(case, "constant", "transportProperties"), HDR.format(cls="dictionary", obj="transportProperties") +
      f"transportModel Newtonian;\nnu {mu/geom.RHO:.9e};\n")
    if model == "laminar":
        tp = "simulationType laminar;\n"
    else:
        tp = "simulationType RAS;\nRAS { RASModel kOmegaSST; turbulence on; printCoeffs on; }\n"
    w(os.path.join(case, "constant", "turbulenceProperties"), HDR.format(cls="dictionary", obj="turbulenceProperties") + tp)
    U_tip = 2 * math.pi * rpm / 60 * g["arm_r1"]
    w(os.path.join(case, "0.orig", "Urel"), HDR.format(cls="volVectorField", obj="Urel") + """
dimensions [0 1 -1 0 0 0 0]; internalField uniform (0 0 0);
boundaryField { outer { type SRFWallVelocity; value uniform (0 0 0); } bottom { type SRFWallVelocity; value uniform (0 0 0); }
  shaft { type noSlip; } anchor { type noSlip; } top { type slip; } }
""")
    w(os.path.join(case, "0.orig", "p"), HDR.format(cls="volScalarField", obj="p") + """
dimensions [0 2 -2 0 0 0 0]; internalField uniform 0;
boundaryField { ".*" { type zeroGradient; } }
""")
    if model == "sst":
        k0 = (0.05 * U_tip) ** 2; om0 = k0 ** 0.5 / (0.07 * g["T"])
        w(os.path.join(case, "0.orig", "k"), HDR.format(cls="volScalarField", obj="k") + f"""
dimensions [0 2 -2 0 0 0 0]; internalField uniform {k0:.6e};
boundaryField {{ top {{ type zeroGradient; }} "(outer|bottom|shaft|anchor)" {{ type kqRWallFunction; value uniform {k0:.6e}; }} }}
""")
        w(os.path.join(case, "0.orig", "omega"), HDR.format(cls="volScalarField", obj="omega") + f"""
dimensions [0 0 -1 0 0 0 0]; internalField uniform {om0:.6e};
boundaryField {{ top {{ type zeroGradient; }} "(outer|bottom|shaft|anchor)" {{ type omegaWallFunction; value uniform {om0:.6e}; }} }}
""")
        w(os.path.join(case, "0.orig", "nut"), HDR.format(cls="volScalarField", obj="nut") + """
dimensions [0 2 -1 0 0 0 0]; internalField uniform 0;
boundaryField { top { type calculated; value uniform 0; } "(outer|bottom|shaft|anchor)" { type nutUSpaldingWallFunction; value uniform 0; } }
""")
    import json
    json.dump(dict(vessel=g, rpm=rpm, mu=mu, model=model, level=lev, mesh=meta), open(os.path.join(case, "meta.json"), "w"), indent=1)
    return case


if __name__ == "__main__":
    a = sys.argv
    print(make(a[1], a[2], float(a[3]), a[4], a[5], a[6] if len(a) > 6 else None))
