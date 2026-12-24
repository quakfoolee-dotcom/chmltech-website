"""Mesh one case: blockMesh, anchor faces -> faceSet, topoSet (faceZone), createBaffles, checkMesh.
Usage: python3 mesh.py cases/<name>"""
import json, os, re, shutil, subprocess, sys
import numpy as np
import foamio

OF = "source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; "


def sh(case, cmd, log):
    with open(os.path.join(case, log), "w") as f:
        r = subprocess.run(["bash", "-c", OF + cmd], cwd=case, stdout=f, stderr=subprocess.STDOUT)
    if r.returncode: raise SystemExit(f"{cmd} failed, see {case}/{log}")


def anchor_faces(case, g):
    m = foamio.Mesh(case)
    Cf = m.Cf[:m.nint]; Sf = m.Sf[:m.nint]
    r = np.hypot(Cf[:, 0], Cf[:, 1]); z = Cf[:, 2]
    nrm = Sf / np.linalg.norm(Sf, axis=1)[:, None]
    in_plane = (np.abs(Cf[:, 1]) < 1e-9 * g["T"] + 1e-7) & (np.abs(nrm[:, 1]) > 0.999)   # theta = 0 or 180 plane
    eps = 1e-6 * g["T"]
    arm = (r > g["arm_r0"] - eps) & (r < g["arm_r1"] + eps) & (z > g["bar_z0"] - eps) & (z < g["arm_z1"] + eps)
    bar = (r > g["r_shaft"] - eps) & (r < g["arm_r1"] + eps) & (z > g["bar_z0"] - eps) & (z < g["bar_z1"] + eps)
    ids = np.nonzero(in_plane & (arm | bar))[0]
    d = os.path.join(case, "constant", "polyMesh", "sets"); os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "anchorFaceSet"), "w") as f:
        f.write('FoamFile\n{\n    version 2.0;\n    format ascii;\n    class faceSet;\n    location "constant/polyMesh/sets";\n    object anchorFaceSet;\n}\n')
        f.write(f"{len(ids)}\n(\n" + "\n".join(map(str, ids)) + "\n)\n")
    area = float(m.magSf[ids].sum())
    exp = 2 * ((g["arm_r1"] - g["arm_r0"]) * (g["arm_z1"] - g["bar_z1"]) + (g["arm_r1"] - g["r_shaft"]) * (g["bar_z1"] - g["bar_z0"]))
    return len(ids), area, exp


def run(case):
    meta = json.load(open(os.path.join(case, "meta.json"))); g = meta["vessel"]
    sh(case, "blockMesh", "log.blockMesh")
    n, a, ae = anchor_faces(case, g)
    print(f"  anchor faces {n}, area {a*1e4:.2f} cm2 (expected {ae*1e4:.2f})")
    sh(case, "topoSet", "log.topoSet")
    sh(case, "createBaffles -overwrite", "log.createBaffles")
    if os.path.exists(os.path.join(case, "0")): shutil.rmtree(os.path.join(case, "0"))
    shutil.copytree(os.path.join(case, "0.orig"), os.path.join(case, "0"))
    sh(case, "checkMesh", "log.checkMesh")
    txt = open(os.path.join(case, "log.checkMesh")).read()
    cells = int(re.search(r"cells:\s+(\d+)", txt).group(1)); ok = "Mesh OK" in txt
    meta["mesh"].update(cells_checkMesh=cells, checkMesh_ok=ok, anchor_faces=n, anchor_area=a, anchor_area_expected=ae)
    json.dump(meta, open(os.path.join(case, "meta.json"), "w"), indent=1)
    print(f"  cells {cells}, checkMesh {'OK' if ok else 'FAILED'}")


if __name__ == "__main__":
    run(os.path.abspath(sys.argv[1]))
