"""CFD series Part 5: 3D 90-degree long-radius bend (r/D = 1.5) in the 1.5 in. sch 40 line at the rated flow.

O-grid blockMesh (centre square + 4 outer blocks) swept along: 40 D straight upstream, the 90-degree bend, 40 D downstream.
k-epsilon with the rough-wall function (Ks 0.045 mm), as the straight-pipe base case. Uniform inlet; the 40 D upstream lets the
flow develop before the bend. Called by cases.py bend.
"""
import math, os, json
import cases as C

RB_D = 1.5            # bend radius / bore (ASME B16.9 long-radius elbow)
LU_D, LD_D = 40, 80   # straight lengths in bores (80 D downstream so the flow re-develops before the fit window)
NC, NR = 10, 10       # O-grid: centre block cells per side, radial cells in the outer blocks
NU_, NB, ND = 60, 36, 120  # axial cells: upstream, bend, downstream (2/3 D in the straights)
S_IN = 0.5            # inner square half-side / R


def frame(st, D):
    """Centreline point, normal (towards the bend centre) and binormal at a station: st = ('u', x<=0) | ('b', theta) | ('d', y>=0)."""
    Rb = RB_D * D
    kind, val = st
    if kind == "u": return (val, 0, 0), (0, 1, 0), (0, 0, 1)
    if kind == "b":
        t = val; return (Rb * math.sin(t), Rb * (1 - math.cos(t)), 0), (-math.sin(t), math.cos(t), 0), (0, 0, 1)
    return (Rb, Rb + val, 0), (-1, 0, 0), (0, 0, 1)


def pt(st, a, c, D):
    o, n, b = frame(st, D)
    return tuple(o[i] + a * n[i] + c * b[i] for i in range(3))


def run():
    D = C.D; R = D / 2; s = S_IN * R
    U = C.vel(1.0)
    name = "bend_15"; c = os.path.join(C.RUN, name)
    stations = [("u", -LU_D * D), ("b", 0.0), ("b", math.pi / 2), ("d", LD_D * D)]
    loc = [(s, s), (-s, s), (-s, -s), (s, -s)] + [(R * math.cos(math.radians(a)), R * math.sin(math.radians(a))) for a in (45, 135, 225, 315)]
    verts = [pt(st, a, cc, D) for st in stations for a, cc in loc]
    V = lambda k, j: 8 * k + j
    blocks, edges = [], []
    seg_n = [NU_, NB, ND]
    for k in range(3):
        nx = seg_n[k]
        b0 = [V(k, 2), V(k, 3), V(k, 0), V(k, 1)]
        blocks.append(f"hex ({' '.join(map(str, b0 + [v + 8 for v in b0]))}) ({NC} {NC} {nx}) simpleGrading (1 1 1)")
        for i in range(4):
            j = (i + 1) % 4
            # outer block i: inner corner i -> outer i -> outer j -> inner j  (x1 radial, x2 around, x3 along the flow)
            bi = [V(k, (3 + i) % 4), V(k, 4 + (3 + i) % 4), V(k, 4 + (3 + j) % 4), V(k, (3 + j) % 4)]
            blocks.append(f"hex ({' '.join(map(str, bi + [v + 8 for v in bi]))}) ({NR} {NC} {nx}) simpleGrading (1 1 1)")
    # circle arcs in each cross-section
    for k, st in enumerate(stations):
        for i, ang in enumerate((90, 180, 270, 0)):
            p = pt(st, R * math.cos(math.radians(ang)), R * math.sin(math.radians(ang)), D)
            edges.append(f"arc {V(k, 4 + i)} {V(k, 4 + (i + 1) % 4)} ({p[0]:.9g} {p[1]:.9g} {p[2]:.9g})")
    # arcs along the bend for every vertex line
    for j, (a, cc) in enumerate(loc):
        p = pt(("b", math.pi / 4), a, cc, D)
        edges.append(f"arc {V(1, j)} {V(2, j)} ({p[0]:.9g} {p[1]:.9g} {p[2]:.9g})")
    vtxt = "\n".join(f"({x:.9g} {y:.9g} {z:.9g})" for x, y, z in verts)

    def face(k):
        fs = [f"({V(k, 2)} {V(k, 3)} {V(k, 0)} {V(k, 1)})"]
        for i in range(4):
            j = (i + 1) % 4
            fs.append(f"({V(k, (3 + i) % 4)} {V(k, 4 + (3 + i) % 4)} {V(k, 4 + (3 + j) % 4)} {V(k, (3 + j) % 4)})")
        return " ".join(fs)
    walls = []
    for k in range(3):
        for i in range(4):
            a, b = V(k, 4 + i), V(k, 4 + (i + 1) % 4)
            walls.append(f"({a} {b} {b + 8} {a + 8})")
    C.w(f"{c}/system/blockMeshDict", "dictionary", "blockMeshDict", f"""convertToMeters 1;
vertices (
{vtxt}
);
blocks (
{chr(10).join(blocks)}
);
edges (
{chr(10).join(edges)}
);
boundary (
 inlet {{ type patch; faces ({face(0)}); }}
 outlet {{ type patch; faces ({face(3)}); }}
 wall {{ type wall; faces ({' '.join(walls)}); }}
);
""")
    iters = 2500
    C.w(f"{c}/system/controlDict", "dictionary", "controlDict", f"""application simpleFoam; startFrom latestTime; stopAt endTime; endTime {iters};
deltaT 1; writeControl timeStep; writeInterval 250; purgeWrite 2; writeFormat ascii; writePrecision 8;
timeFormat general; runTimeModifiable false;
""")
    C.w(f"{c}/system/fvSchemes", "dictionary", "fvSchemes", """ddtSchemes { default steadyState; }
gradSchemes { default Gauss linear; grad(U) cellLimited Gauss linear 1; }
divSchemes { default none; div(phi,U) bounded Gauss linearUpwind grad(U); div(phi,k) bounded Gauss upwind;
 div(phi,epsilon) bounded Gauss upwind; div((nuEff*dev2(T(grad(U))))) Gauss linear; }
laplacianSchemes { default Gauss linear limited corrected 0.5; }
interpolationSchemes { default linear; }
snGradSchemes { default limited corrected 0.5; }
wallDist { method meshWave; }
""")
    C.w(f"{c}/system/fvSolution", "dictionary", "fvSolution", """solvers {
 p { solver GAMG; smoother GaussSeidel; tolerance 1e-9; relTol 0.05; minIter 1; }
 "(U|k|epsilon)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-10; relTol 0.1; minIter 1; } }
SIMPLE { nNonOrthogonalCorrectors 1; consistent yes; residualControl { p 1e-6; U 1e-7; "(k|epsilon)" 1e-7; } }
relaxationFactors { equations { U 0.9; ".*" 0.8; } fields { p 1; } }
""")
    C.w(f"{c}/constant/transportProperties", "dictionary", "transportProperties", f"transportModel Newtonian; nu {C.NU};\n")
    C.w(f"{c}/constant/turbulenceProperties", "dictionary", "turbulenceProperties",
        "simulationType RAS; RAS { RASModel kEpsilon; turbulence on; printCoeffs on; }\n")
    k0 = 1.5 * (0.05 * U) ** 2; e0 = 0.09 ** 0.75 * k0 ** 1.5 / (0.07 * D)
    io = "inlet { type fixedValue; value uniform %s; } outlet { type zeroGradient; }"
    C.w(f"{c}/0/U", "volVectorField", "U", f"dimensions [0 1 -1 0 0 0 0]; internalField uniform ({U} 0 0);\nboundaryField {{ wall {{ type noSlip; }} inlet {{ type fixedValue; value uniform ({U} 0 0); }} outlet {{ type inletOutlet; inletValue uniform (0 0 0); value uniform (0 0 0); }} }}\n")
    C.w(f"{c}/0/p", "volScalarField", "p", "dimensions [0 2 -2 0 0 0 0]; internalField uniform 0;\nboundaryField { wall { type zeroGradient; } inlet { type zeroGradient; } outlet { type fixedValue; value uniform 0; } }\n")
    C.w(f"{c}/0/nut", "volScalarField", "nut", f"dimensions [0 2 -1 0 0 0 0]; internalField uniform 0;\nboundaryField {{ wall {{ type nutkRoughWallFunction; Ks uniform {C.EPS}; Cs uniform 0.5; value uniform 0; }} inlet {{ type calculated; value uniform 0; }} outlet {{ type calculated; value uniform 0; }} }}\n")
    C.w(f"{c}/0/k", "volScalarField", "k", f"dimensions [0 2 -2 0 0 0 0]; internalField uniform {k0};\nboundaryField {{ wall {{ type kqRWallFunction; value uniform {k0}; }} {io % k0} }}\n".replace("outlet { type zeroGradient; }", f"outlet {{ type inletOutlet; inletValue uniform {k0}; value uniform {k0}; }}"))
    C.w(f"{c}/0/epsilon", "volScalarField", "epsilon", f"dimensions [0 2 -3 0 0 0 0]; internalField uniform {e0};\nboundaryField {{ wall {{ type epsilonWallFunction; value uniform {e0}; }} {io % e0} }}\n".replace("outlet { type zeroGradient; }", f"outlet {{ type inletOutlet; inletValue uniform {e0}; value uniform {e0}; }}"))
    C.sh(c, "blockMesh", "log.blockMesh")
    C.sh(c, "checkMesh", "log.checkMesh")
    C.sh(c, "simpleFoam", "log.simpleFoam")
    C.sh(c, "foamToVTK -latestTime -legacy -noFaceZones -noPointValues", "log.vtk")
    json.dump(dict(name=name, U=U, nu=C.NU, model="kEpsilon", D=D, rb_d=RB_D, lu_d=LU_D, ld_d=LD_D, nc=NC, nr=NR,
                   axial=[NU_, NB, ND], cells=(NC * NC + 4 * NR * NC) * (NU_ + NB + ND)),
              open(os.path.join(c, "meta.json"), "w"), indent=1)
    print("done", name)
