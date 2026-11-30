"""Mesh one case: blockMesh, snappyHexMesh (impeller baffles), tank baffles from mesh faces, MRF zone, checkMesh.
Usage: python3 mesh.py cases/<name>"""
import math, os, shutil, subprocess, sys
import numpy as np
import reactor as R
import foamio

OF = "source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; "


def sh(case, cmd, log):
    with open(os.path.join(case, log), "w") as f:
        r = subprocess.run(["bash", "-c", OF + cmd], cwd=case, stdout=f, stderr=subprocess.STDOUT)
    if r.returncode: raise SystemExit(f"{cmd} failed, see {log}")


def baffle_faces(case, imp):
    m = foamio.Mesh(case)
    Cf = m.Cf[:m.nint]; Sf = m.Sf[:m.nint]
    r = np.hypot(Cf[:, 0], Cf[:, 1]); th = np.degrees(np.arctan2(Cf[:, 1], Cf[:, 0])) % 360
    sel = np.zeros(m.nint, bool)
    for tb in R.BAFFLES[imp]:
        n = np.array([-math.sin(math.radians(tb)), math.cos(math.radians(tb)), 0.0])     # normal of the radial plane
        on = np.abs(Cf @ n) < 1e-6 * 10 + 2e-4
        ang = np.abs(((th - tb) + 180) % 360 - 180) < 5
        al = np.abs(np.abs((Sf @ n) / np.linalg.norm(Sf, axis=1)) - 1) < 1e-3
        sel |= on & ang & al & (r > R.R - R.B) & (r < R.R)
    ids = np.nonzero(sel)[0]
    exp = sum(1 for _ in R.BAFFLES[imp])
    d = os.path.join(case, "constant", "polyMesh", "sets"); os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "baffleFaces"), "w") as f:
        f.write('FoamFile\n{\n    version 2.0;\n    format ascii;\n    class faceSet;\n    location "constant/polyMesh/sets";\n    object baffleFaces;\n}\n')
        f.write(f"{len(ids)}\n(\n" + "\n".join(map(str, ids)) + "\n)\n")
    area = float(np.linalg.norm(Sf[ids], axis=1).sum())
    return len(ids), area, exp * R.B * R.H


def run(case, imp):
    sh(case, "blockMesh", "log.blockMesh")
    sh(case, "snappyHexMesh -overwrite", "log.snappyHexMesh")
    n, a, a_exp = baffle_faces(case, imp)
    print(f"  baffle faces {n}, area {a:.4f} m2 (expected {a_exp:.4f})")
    sh(case, "topoSet", "log.topoSet")
    sh(case, "createBaffles -overwrite", "log.createBaffles")
    for d in ("0",):
        if os.path.exists(os.path.join(case, d)): shutil.rmtree(os.path.join(case, d))
    shutil.copytree(os.path.join(case, "0.orig"), os.path.join(case, "0"))
    sh(case, "checkMesh", "log.checkMesh")
    txt = open(os.path.join(case, "log.checkMesh")).read()
    cells = int(__import__("re").search(r"cells:\s+(\d+)", txt).group(1))
    ok = "Mesh OK" in txt
    print(f"  cells {cells}, checkMesh {'OK' if ok else 'FAILED'}")
    return cells, ok


if __name__ == "__main__":
    case = os.path.abspath(sys.argv[1]); imp = os.path.basename(case).split("_")[0]
    run(case, imp)
