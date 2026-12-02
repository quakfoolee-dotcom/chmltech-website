"""Check the thermal solver against exact laminar results (Chmltech Online Journal, Vol. 106, Issue 26).

Usage: python3 validate.py            (writes validation.json; needs blockMesh from OpenFOAM v1912)
The temperature solver (thermal.py) is run on meshes of the same kind as the jacket cases, but with the exact laminar
velocity profile in place of a solved one, and the Nusselt number for walls at constant temperature is compared with the
exact values (Shah and London 1978):
  circular pipe, half disc with a symmetry plane, heated all round ..... Nu = 3.6568
  parallel plates, one wall heated, the other adiabatic ................ Nu = 4.8608
  parallel plates, both walls heated ................................... Nu = 7.5407
(Nusselt numbers on the hydraulic diameter: 2R for the pipe, twice the gap for the plates). Three meshes each, every
cell count four times the last, so the convergence of the discretization can be seen.
"""
import json, math, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import meshes as M, thermal as TH
from case import H

OUT = os.path.join(HERE, "cases_validation")
EXACT = dict(pipe=3.6568, plates_one=4.8608, plates_two=7.5407)
NU, PR = 1e-6, 5.0                         # any laminar values: Nu does not depend on Re or Pr in fully developed flow


def mesh(case, bm):
    os.makedirs(os.path.join(case, "system"), exist_ok=True); os.makedirs(os.path.join(case, "constant"), exist_ok=True)
    open(os.path.join(case, "system", "blockMeshDict"), "w").write(bm)
    open(os.path.join(case, "system", "controlDict"), "w").write(H("dictionary", "controlDict") +
        "application blockMesh;\nstartFrom startTime;\nstartTime 0;\nstopAt endTime;\nendTime 1;\ndeltaT 1;\n"
        "writeControl timeStep;\nwriteInterval 1;\n")
    r = subprocess.run("source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; blockMesh", cwd=case, shell=True,
                       capture_output=True, text=True, executable="/bin/bash")
    if r.returncode:
        raise SystemExit(f"blockMesh failed in {case}:\n{r.stdout[-2000:]}{r.stderr[-2000:]}")
    open(os.path.join(case, "log.blockMesh"), "w").write(r.stdout)


def pipe(level):
    R, L = 0.01, 0.002
    m = 2 ** (level + 1)
    nc, ny, nr = 6 * m, 12 * m, 8 * m
    case = os.path.join(OUT, f"pipe_{level}")
    mesh(case, M.halfdisc(R, L, 1, nc, ny, nr, R / (16 * m), {"flat": ("sym", "symmetryPlane"), "arc": ("vessel", "wall")}, 0))
    ub = 1.0
    u = lambda Cf: 2 * ub * (1 - (Cf[:, 0] ** 2 + Cf[:, 1] ** 2) / R ** 2)
    r = TH.solve(case, "0", NU, PR, 0.85, ["vessel"], u_override=u)
    h_over = r["h_over_rhocp"]                 # = Q lam / P ; Nu = h Dh / k = (h/rho cp) Dh Pr / nu
    nu_ = h_over * 2 * R * PR / NU
    return dict(case=f"pipe_{level}", cells=r["ncells"], Nu=nu_, exact=EXACT["pipe"], error=nu_ / EXACT["pipe"] - 1,
                iterations=r["iterations"])


def plates(level, both):
    G, W, L = 0.01, 0.01, 0.002
    m = 2 ** level
    ny = 16 * m
    case = os.path.join(OUT, f"plates_{level}")
    if not os.path.exists(os.path.join(case, "constant", "polyMesh")):
        mesh(case, M.rect(W, G, L, 1, 4, ny, G / (8 * ny), 0))
    u = lambda Cf: 6 * 1.0 * (Cf[:, 1] / G) * (1 - Cf[:, 1] / G)
    heated = ["vessel", "shell"] if both else ["vessel"]
    r = TH.solve(case, "0", NU, PR, 0.85, heated, u_override=u)
    h_over = r["h_over_rhocp"]
    nu_ = h_over * 2 * G * PR / NU
    key = "plates_two" if both else "plates_one"
    return dict(case=f"plates_{level}_{'both' if both else 'one'}", cells=r["ncells"], Nu=nu_, exact=EXACT[key],
                error=nu_ / EXACT[key] - 1, iterations=r["iterations"])


def main():
    res = dict(pipe=[pipe(l) for l in range(3)], plates_one=[plates(l, False) for l in range(3)],
               plates_two=[plates(l, True) for l in range(3)])
    json.dump(res, open(os.path.join(HERE, "validation.json"), "w"), indent=1)
    return res


if __name__ == "__main__":
    for k, rows in main().items():
        for r in rows: print(f"{r['case']:22s} cells {r['cells']:6d}  Nu {r['Nu']:.4f}  exact {r['exact']}  error {r['error'] * 100:+.2f}%")
