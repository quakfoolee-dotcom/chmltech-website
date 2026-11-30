"""CFD series Part 2: writes the OpenFOAM v1912 case for laminar flow over a backward-facing step at Re = 800.

Geometry and conditions follow the benchmark of Gartling (1990): outlet channel height H = 1, step height H/2,
domain 0 <= x <= 30, parabolic inflow u = 24 y (0.5 - y) over the upper half (mean velocity 1), Re = U H / nu = 800.
Usage: python3 make_case.py <case_dir> <nx> <ny_half>
"""
import os, sys
case, NX, NYH = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
L, NU = 30.0, 1.0 / 800.0
os.makedirs(case + "/system", exist_ok=True); os.makedirs(case + "/constant", exist_ok=True); os.makedirs(case + "/0", exist_ok=True)
H = lambda cls, obj: f'FoamFile {{ version 2.0; format ascii; class {cls}; object {obj}; }}\n'
W = lambda p, s: open(os.path.join(case, p), "w").write(s)
W("system/blockMeshDict", H("dictionary", "blockMeshDict") + f"""
convertToMeters 1;
vertices ( (0 -0.5 0) ({L} -0.5 0) ({L} 0 0) (0 0 0) (0 -0.5 0.1) ({L} -0.5 0.1) ({L} 0 0.1) (0 0 0.1)
           ({L} 0.5 0) (0 0.5 0) ({L} 0.5 0.1) (0 0.5 0.1) );
blocks ( hex (0 1 2 3 4 5 6 7) ({NX} {NYH} 1) simpleGrading (1 1 1)
         hex (3 2 8 9 7 6 10 11) ({NX} {NYH} 1) simpleGrading (1 1 1) );
boundary (
 inlet  {{ type patch; faces ((9 11 7 3)); }}
 step   {{ type wall;  faces ((0 4 7 3)); }}
 outlet {{ type patch; faces ((1 2 6 5) (2 8 10 6)); }}
 walls  {{ type wall;  faces ((0 1 5 4) (9 8 10 11)); }}
 frontAndBack {{ type empty; faces ((0 3 2 1) (3 9 8 2) (4 5 6 7) (7 6 10 11)); }}
);
""")
dy = 0.5 / NYH
ys = [(j + 0.5) * dy for j in range(NYH)]
prof = "\n".join(f"({24 * y * (0.5 - y):.8f} 0 0)" for y in ys)
W("0/U", H("volVectorField", "U") + f"""
dimensions [0 1 -1 0 0 0 0]; internalField uniform (0 0 0);
boundaryField {{
 inlet {{ type fixedValue; value nonuniform List<vector> {NYH} (
{prof}
); }}
 step {{ type noSlip; }} walls {{ type noSlip; }}
 outlet {{ type zeroGradient; }}
 frontAndBack {{ type empty; }} }}
""")
W("0/p", H("volScalarField", "p") + """
dimensions [0 2 -2 0 0 0 0]; internalField uniform 0;
boundaryField { inlet { type zeroGradient; } step { type zeroGradient; } walls { type zeroGradient; }
 outlet { type fixedValue; value uniform 0; } frontAndBack { type empty; } }
""")
W("constant/transportProperties", H("dictionary", "transportProperties") + f"transportModel Newtonian;\nnu {NU:.10g};\n")
W("constant/turbulenceProperties", H("dictionary", "turbulenceProperties") + "simulationType laminar;\n")
W("system/controlDict", H("dictionary", "controlDict") + """
application simpleFoam; startFrom latestTime; startTime 0; stopAt endTime; endTime 20000; deltaT 1;
writeControl timeStep; writeInterval 250; purgeWrite 1; writeFormat ascii; writePrecision 8;
writeCompression off; timeFormat general; timePrecision 6; runTimeModifiable true;
""")
W("system/fvSchemes", H("dictionary", "fvSchemes") + """
ddtSchemes { default steadyState; } gradSchemes { default Gauss linear; }
divSchemes { default none; div(phi,U) bounded Gauss linearUpwind grad(U); div((nuEff*dev2(T(grad(U))))) Gauss linear; }
laplacianSchemes { default Gauss linear corrected; } interpolationSchemes { default linear; } snGradSchemes { default corrected; }
""")
W("system/fvSolution", H("dictionary", "fvSolution") + """
solvers { p { solver GAMG; smoother GaussSeidel; tolerance 1e-9; relTol 0.01; }
 U { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-10; relTol 0.05; } }
SIMPLE { nNonOrthogonalCorrectors 0; consistent yes; pRefCell 0; pRefValue 0;
 residualControl { p 1e-6; U 1e-8; } }
relaxationFactors { equations { U 0.9; ".*" 0.9; } fields { p 1; } }
""")
print("case written", case, NX, NYH)
