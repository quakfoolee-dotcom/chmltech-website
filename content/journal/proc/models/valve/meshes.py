"""Axisymmetric block meshes (5 degree wedge about the x axis) for the orifice and the globe valve trim.

The domain is a grid of x segments and r bands; a block is meshed where the (segment, band) cell is fluid. Each segment
and band carries its own cell count and grading, shared by every block in its column or row, so neighbouring blocks
always match. Cell sizes are set at the segment and band ends and grow geometrically between them.
"""
import math
import valve as Vv

WEDGE = math.radians(2.5)


def split(L, a, b):
    """Cells and blockMesh grading for length L with first cell a and last cell b."""
    if abs(a - b) / max(a, b) < 1e-6 or L <= max(a, b):
        n = max(1, round(L / max(a, b) if L <= max(a, b) else L / a)); return n, 1.0
    q = (L - a) / (L - b)
    n = max(1, round(1 + math.log(b / a) / math.log(q)))
    return n, b / a


def layout(kind, level=1.0, lift="full"):
    """x nodes, r nodes (position, cell size) and the fluid map. level scales every cell size by 1/level."""
    f0 = 0.30e-3 / level           # cell size at the sharp edges
    k = 1.0 / level                # every other cell size scales the same way
    R = Vv.R
    if kind == "pipe":            # one-cell-long periodic pipe with the orifice mesh's radial bands (developed-inlet precursor)
        r_ = Vv.D_O / 2; L = 4e-3 * k
        xs = [(0.0, L), (L, L)]
        rs = [(0.0, 1.2e-3 * k), (r_, f0), (R, 1.0e-3 * k)]
        fluid = [[1, 1]]
        info = dict(valve_in=0.0, valve_out=0.0, d=Vv.D_O, r_over={})
    elif kind == "orifice":
        r_ = Vv.D_O / 2; e = Vv.E_PLATE
        xs = [(-10 * Vv.D, 4e-3 * k), (0.0, f0), (e, f0), (12 * Vv.D, 6e-3 * k)]
        rs = [(0.0, 1.2e-3 * k), (r_, f0), (R, 1.0e-3 * k)]
        fluid = [[1, 1], [1, 0], [1, 1]]
        info = dict(valve_in=0.0, valve_out=e, d=Vv.D_O, r_over={})
    else:
        g = Vv.trim(lift)
        Rst, Rs, Rp, Rb = g["Dstem"] / 2, g["Ds"] / 2, g["Dp"] / 2, g["Db"] / 2
        R1, R2 = g["Rstep"]                       # the stepped outlet of the body: Rb -> R1 -> R2 -> R
        x1 = g["ts"]; x2 = x1 + g["h"]; x3 = x2 + g["tp"]; x4 = x3 + g["Lc"]; Ls = g["Lt"] / 3
        x5, x6, x7 = x4 + Ls, x4 + 2 * Ls, x4 + 3 * Ls
        fh = min(f0, g["h"] / 12 * k)  # at least 12 cells across the gap between seat and plug (8 on the coarse mesh)
        xs = [(-10 * Vv.D, 4e-3 * k), (0.0, f0), (x1, fh), (x2, fh), (x3, f0), (x4, 0.6e-3 * k), (x5, 0.6e-3 * k), (x6, 0.6e-3 * k),
              (x7, 0.6e-3 * k), (x7 + 12 * Vv.D, 6e-3 * k)]
        rs = [(0.0, 1.2e-3 * k), (Rst, 0.6e-3 * k), (Rs, f0), (Rp, f0), (R, 0.6e-3 * k), (R2, 0.6e-3 * k), (R1, 0.6e-3 * k), (Rb, 1.2e-3 * k)]
        #           b0 b1 b2 b3 b4 b5 b6     bands: axis-stem, stem-seat, seat-plug, plug-pipe, then the body in three rings
        fluid = [[1, 1, 1, 1, 0, 0, 0],   # s0 inlet pipe
                 [1, 1, 0, 0, 0, 0, 0],   # s1 seat ring bore (square-edged entry)
                 [1, 1, 1, 1, 1, 1, 1],   # s2 gap between seat and plug
                 [0, 0, 0, 1, 1, 1, 1],   # s3 alongside the plug disc
                 [0, 1, 1, 1, 1, 1, 1],   # s4 body chamber behind the plug
                 [0, 1, 1, 1, 1, 1, 0],   # s5 first step of the body outlet
                 [0, 1, 1, 1, 1, 0, 0],   # s6 second step
                 [0, 1, 1, 1, 0, 0, 0],   # s7 third step: pipe diameter
                 [0, 1, 1, 1, 0, 0, 0]]   # s8 outlet pipe (stem carried through)
        info = dict(valve_in=0.0, valve_out=x7, r_over={},
                    **{q: g[q] for q in ("Ds", "Dp", "Dstem", "Db", "ts", "tp", "Lc", "Lt", "h", "Rstep")})
    return xs, rs, fluid, info


def blockmesh(kind, level=1.0, lift="full"):
    xs, rs, fluid, info = layout(kind, level, lift)
    segs = [split(xs[i + 1][0] - xs[i][0], xs[i][1], xs[i + 1][1]) for i in range(len(xs) - 1)]
    bands = [split(rs[j + 1][0] - rs[j][0], rs[j][1], rs[j + 1][1]) for j in range(len(rs) - 1)]
    pts, idx = [], {}

    r_over = info.pop("r_over")

    def P(i, j, side):
        x, r = xs[i][0], r_over.get((i, j), rs[j][0])
        key = (i, j, 0 if r == 0 else side)
        if key not in idx:
            idx[key] = len(pts)
            s = -1 if side == 0 else 1
            pts.append((x, r * math.cos(WEDGE), s * r * math.sin(WEDGE)))
        return idx[key]

    blocks, patches = [], {"inlet": [], "outlet": [], "back": [], "front": [], "axis": []}
    ncell = 0
    for i, row in enumerate(fluid):
        for j, fl in enumerate(row):
            if not fl: continue
            v = [P(i, j, 0), P(i + 1, j, 0), P(i + 1, j + 1, 0), P(i, j + 1, 0),
                 P(i, j, 1), P(i + 1, j, 1), P(i + 1, j + 1, 1), P(i, j + 1, 1)]
            (nx, gx), (nr, gr) = segs[i], bands[j]
            blocks.append(f"    hex ({' '.join(map(str, v))}) ({nx} {nr} 1) simpleGrading ({gx:.6g} {gr:.6g} 1)")
            ncell += nx * nr
            patches["back"].append((v[0], v[3], v[2], v[1])); patches["front"].append((v[4], v[5], v[6], v[7]))
            if i == 0: patches["inlet"].append((v[0], v[4], v[7], v[3]))
            if i == len(fluid) - 1: patches["outlet"].append((v[1], v[2], v[6], v[5]))
            if j == 0: patches["axis"].append((v[0], v[1], v[5], v[4]))
    types = dict(inlet="patch", outlet="patch", back="wedge", front="wedge", axis="empty")
    out = ["FoamFile { version 2.0; format ascii; class dictionary; object blockMeshDict; }", "convertToMeters 1;", "vertices ("]
    out += [f"    ({x:.9g} {y:.9g} {z:.9g})" for x, y, z in pts] + [");", "blocks ("] + blocks + [");", "edges ();", "boundary ("]
    for name, faces in patches.items():
        if not faces: continue
        out.append(f"    {name} {{ type {types[name]}; faces (")
        out += [f"        ({' '.join(map(str, f))})" for f in faces]
        out.append("    ); }")
    out += [");", "defaultPatch { name walls; type wall; }", "mergePatchPairs ();"]
    info.update(cells=ncell, x_nodes=[x for x, _ in xs], r_nodes=[r for r, _ in rs], f0=xs[1][1])
    return "\n".join(out) + "\n", info


if __name__ == "__main__":
    import sys
    for kd in ("orifice", "trim"):
        for lv in (2 ** -0.5, 1, 2 ** 0.5): _, inf = blockmesh(kd, lv); print(kd, round(lv, 3), inf["cells"])
