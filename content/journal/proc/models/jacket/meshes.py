"""blockMesh dictionaries for the jacket channels (Chmltech Online Journal, Vol. 106, Issue 26).

All meshes resolve the walls (first cell at y+ below 1), so no thermal wall function is needed: the heat flux comes
from the solved temperature gradient at the wall. Flow is along +z. The inlet is a mapped (recycling) patch that copies
velocity, turbulence and temperature from a plane one period downstream, so a short domain behaves as a fully
developed channel (Lund et al. 1998 style recycling; for temperature the profile is rescaled to a fixed mean, which is
the self-similar condition for a wall held at constant temperature).

  pipe / halfpipe : half disc of radius R (flat side y = 0, curved side the pipe wall); 4 blocks
  rect            : rectangular duct, width W (x) by gap G (y); 1 block, both directions graded to the walls
  dimple          : channel of gap G between the vessel (z' = 0) and the outer sheet, triangular pattern of weld posts,
                    unit cell 2 periods long; background block for snappyHexMesh (posts cut by snappy)
"""
import math

HEAD = """FoamFile
{
    version     2.0;
    format      ascii;
    class       dictionary;
    object      blockMeshDict;
}
"""


def growth(length, n, first):
    """Cell-to-cell ratio r of a geometric progression of n cells, first cell `first`, total `length`."""
    if first * n >= length: return 1.0
    lo, hi = 1.0 + 1e-9, 3.0
    for _ in range(200):
        r = (lo + hi) / 2
        if first * (r ** n - 1) / (r - 1) > length: hi = r
        else: lo = r
    return r


def seg_grading(length, n, first, ratio=None):
    """One geometric progression along an edge: first cell `first` at the start. Returns (blockMesh expansion ratio,
    cell-to-cell growth). Growth above 1.25 means too few cells for that first cell."""
    r = growth(length, n, first)
    return f"{r ** (n - 1):.6g}", r


def _segs(spec, n):
    if not spec.startswith("(("): return [(1.0, n, float(spec))]
    return [(float(f), int(k), float(e)) for f, k, e in (p.strip("() ").split() for p in spec[1:-1].replace(") (", ")|(").split("|"))]


def two_sided(length, n, first, ratio=1.15):
    """Grading dense at both ends: the first half graded away from the start, the second half mirrored."""
    h = n // 2
    s1 = _segs(seg_grading(length / 2, h, first, ratio)[0], h)
    s2 = _segs(seg_grading(length / 2, n - h, first, ratio)[0], n - h)
    parts = [(f / 2, k, e) for f, k, e in s1] + [(f / 2, k, 1 / e) for f, k, e in reversed(s2)]
    return "(" + " ".join(f"({f:.6g} {k} {e:.6g})" for f, k, e in parts) + ")"


def reverse(spec):
    """The same multi-grading read from the other end of the edge."""
    if not spec.startswith("(("): return f"{1 / float(spec):.6g}"
    parts = [p.strip("() ").split() for p in spec[1:-1].replace(") (", ")|(").split("|")]
    return "(" + " ".join(f"({f} {n} {1 / float(e):.6g})" for f, n, e in reversed(parts)) + ")"


def halfdisc(R, L, nz, nc, ny, nr, first, patches, offset):
    """Half disc of radius R (flat side on y = 0), extruded L along z. `patches` maps 'flat' and 'arc' to (name, type).
    nc: cells across the core (and along the top arc), ny: cells up the core (and along each side arc), nr: radial cells
    in the three outer blocks; `first` the first cell at both walls. The inlet (z = 0) is mapped from z = offset."""
    c, h = 0.45 * R, 0.6 * R
    th1 = math.atan2(h, c); th2 = math.pi - th1
    A = lambda t: (R * math.cos(t), R * math.sin(t))
    v = [(-c, 0), (c, 0), (c, h), (-c, h), (R, 0), A(th1), A(th2), (-R, 0)]
    pts = [(x, y, 0.0) for x, y in v] + [(x, y, L) for x, y in v]
    gy, _ = seg_grading(h, ny, first)                   # core, up from the flat wall
    rad_right = math.hypot(R - c, 0)                    # radial edge length on the flat wall (right block)
    gr, _ = seg_grading(0.25 * R + 0.3 * R, nr, first)  # radial, dense at the arc (read from the arc)
    gr_in = reverse(gr)                                 # read from the core towards the arc
    hexes = []
    # core: dir1 x (0->1), dir2 y (0->3), dir3 z
    hexes.append(f"hex (0 1 2 3 8 9 10 11) ({nc} {ny} {nz}) edgeGrading (1 1 1 1 {gy} {gy} {gy} {gy} 1 1 1 1)")
    # right: v0=1 v1=4 v2=5 v3=2 ; dir1 radial out (1->4), dir2 up (4->5 arc, 1->2 core edge)
    hexes.append(f"hex (1 4 5 2 9 12 13 10) ({nr} {ny} {nz}) edgeGrading ({gr_in} {gr_in} {gr_in} {gr_in} {gy} {gy} {gy} {gy} 1 1 1 1)")
    # top: v0=2 v1=5 v2=6 v3=3 ; dir1 radial out (2->5), dir2 along the top (5->6, 2->3)
    hexes.append(f"hex (2 5 6 3 10 13 14 11) ({nr} {nc} {nz}) edgeGrading ({gr_in} {gr_in} {gr_in} {gr_in} 1 1 1 1 1 1 1 1)")
    # left: v0=3 v1=6 v2=7 v3=0 ; dir1 radial out (3->6), dir2 down (6->7 arc, 3->0 core edge): dense at the bottom
    gyr = reverse(gy)
    hexes.append(f"hex (3 6 7 0 11 14 15 8) ({nr} {ny} {nz}) edgeGrading ({gr_in} {gr_in} {gr_in} {gr_in} {gyr} {gyr} {gyr} {gyr} 1 1 1 1)")
    m1, m2 = (0.5 * (th1 + 0), 0.5 * (th1 + th2))
    arcs = []
    for z, o in ((0.0, 0), (L, 8)):
        for a, b, t in ((4, 5, 0.5 * th1), (5, 6, math.pi / 2), (6, 7, 0.5 * (th2 + math.pi))):
            x, y = A(t); arcs.append(f"arc {a + o} {b + o} ({x:.9g} {y:.9g} {z:.9g})")
    flat_name, flat_type = patches["flat"]
    arc_name, arc_type = patches["arc"]
    bnd = f"""
    inlet
    {{
        type            cyclic;
        neighbourPatch  outlet;
        faces ((0 3 2 1) (1 2 5 4) (2 3 6 5) (3 0 7 6));
    }}
    outlet
    {{
        type cyclic;
        neighbourPatch inlet;
        faces ((8 9 10 11) (9 12 13 10) (10 13 14 11) (11 14 15 8));
    }}
    {flat_name}
    {{
        type {flat_type};
        faces ((0 1 9 8) (1 4 12 9) (7 0 8 15));
    }}
    {arc_name}
    {{
        type {arc_type};
        faces ((4 5 13 12) (5 6 14 13) (6 7 15 14));
    }}
"""
    return _dict(pts, hexes, arcs, bnd)


def rect(W, G, L, nz, nx, ny, first, offset):
    """Rectangular channel W (x, the baffle pitch) by G (y, the jacket gap); y = 0 is the vessel wall (heated), y = G the
    jacket shell, x = 0 and x = W the baffles (adiabatic)."""
    pts = [(0, 0, 0), (W, 0, 0), (W, G, 0), (0, G, 0), (0, 0, L), (W, 0, L), (W, G, L), (0, G, L)]
    gx, gy = two_sided(W, nx, first), two_sided(G, ny, first)
    hexes = [f"hex (0 1 2 3 4 5 6 7) ({nx} {ny} {nz}) simpleGrading ({gx} {gy} 1)"]
    bnd = f"""
    inlet
    {{
        type            cyclic;
        neighbourPatch  outlet;
        faces ((0 3 2 1));
    }}
    outlet {{ type cyclic; neighbourPatch inlet; faces ((4 5 6 7)); }}
    vessel {{ type wall; faces ((0 1 5 4)); }}
    shell {{ type wall; faces ((3 7 6 2)); }}
    baffles {{ type wall; faces ((0 4 7 3) (1 2 6 5)); }}
"""
    return _dict(pts, hexes, [], bnd)


def dimple_background(P, G, nper, nx, ny, nzg, first):
    """Background block for the dimple cell: x across the flow (one spanwise period P*sqrt(3)), z along the flow (two
    periods 2P), y across the gap G (y = 0 the vessel, heated; y = G the sheet). Spanwise faces are cyclic."""
    W, L = P * math.sqrt(3), 2 * P
    pts = [(0, 0, 0), (W, 0, 0), (W, G, 0), (0, G, 0), (0, 0, L), (W, 0, L), (W, G, L), (0, G, L)]
    gy = two_sided(G, nzg, first)
    hexes = [f"hex (0 1 2 3 4 5 6 7) ({nx} {nzg} {ny}) simpleGrading (1 {gy} 1)"]
    bnd = f"""
    inlet
    {{
        type            cyclic;
        neighbourPatch  outlet;
        faces ((0 3 2 1));
    }}
    outlet {{ type cyclic; neighbourPatch inlet; faces ((4 5 6 7)); }}
    vessel {{ type wall; faces ((0 1 5 4)); }}
    sheet {{ type wall; faces ((3 7 6 2)); }}
    side0 {{ type cyclic; neighbourPatch side1; faces ((0 4 7 3)); }}
    side1 {{ type cyclic; neighbourPatch side0; faces ((1 2 6 5)); }}
"""
    return _dict(pts, hexes, [], bnd)


def _dict(pts, hexes, arcs, bnd):
    s = HEAD + "convertToMeters 1;\n\nvertices\n(\n" + "".join(f"    ({x:.9g} {y:.9g} {z:.9g})\n" for x, y, z in pts) + ");\n\n"
    s += "blocks\n(\n" + "".join(f"    {h}\n" for h in hexes) + ");\n\n"
    s += "edges\n(\n" + "".join(f"    {a}\n" for a in arcs) + ");\n\n"
    s += "boundary\n(" + bnd + ");\n\nmergePatchPairs\n(\n);\n"
    return s


def dimple_posts(P):
    """Weld-post centres (x, z) in the unit cell W = P*sqrt(3) wide, 2P long: an equilateral triangle of pitch P, with
    rows along the flow (z) and every second row offset by P/2. No post touches a periodic face."""
    W = P * math.sqrt(3)
    base = [(W / 4, P / 4), (3 * W / 4, 3 * P / 4)]
    return [(x, z + k * P) for k in (0, 1) for x, z in base]


def cylinder_stl(centres, r, y0, y1, nseg=72):
    """ASCII STL of closed cylinders with axes along y (one solid per post)."""
    s = ""
    for i, (cx, cz) in enumerate(centres):
        s += f"solid post{i}\n"
        ang = [2 * math.pi * k / nseg for k in range(nseg)]
        P = [(cx + r * math.cos(a), cz + r * math.sin(a)) for a in ang]

        def tri(a, b, c):
            ux, uy, uz = (b[k] - a[k] for k in range(3)); vx, vy, vz = (c[k] - a[k] for k in range(3))
            n = (uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx); m = math.sqrt(sum(t * t for t in n)) or 1
            return (f"  facet normal {n[0]/m:.6g} {n[1]/m:.6g} {n[2]/m:.6g}\n    outer loop\n" +
                    "".join(f"      vertex {p[0]:.9g} {p[1]:.9g} {p[2]:.9g}\n" for p in (a, b, c)) + "    endloop\n  endfacet\n")
        for k in range(nseg):
            (x0, z0), (x1, z1) = P[k], P[(k + 1) % nseg]
            a, b, c, d = (x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0)
            s += tri(a, c, b) + tri(a, d, c)
            s += tri((cx, y0, cz), b, a) + tri((cx, y1, cz), d, c)
        s += f"endsolid post{i}\n"
    return s


def snappy_dict(location, level=1, layers=3):
    return HEAD.replace("blockMeshDict", "snappyHexMeshDict") + f"""
castellatedMesh true;
snap            true;
addLayers       {'true' if layers else 'false'};
geometry {{ posts.stl {{ type triSurfaceMesh; name posts; }} }}
castellatedMeshControls
{{
    maxLocalCells 2000000; maxGlobalCells 4000000; minRefinementCells 0; maxLoadUnbalance 0.1;
    nCellsBetweenLevels 3;
    features ();
    refinementSurfaces {{ posts {{ level ({level} {level}); patchInfo {{ type wall; }} }} }}
    resolveFeatureAngle 30;
    refinementRegions {{ }}
    locationInMesh ({location[0]:.9g} {location[1]:.9g} {location[2]:.9g});
    allowFreeStandingZoneFaces false;
}}
snapControls {{ nSmoothPatch 3; tolerance 2.0; nSolveIter 50; nRelaxIter 5; nFeatureSnapIter 10; implicitFeatureSnap true; explicitFeatureSnap false; multiRegionFeatureSnap false; }}
addLayersControls
{{
    relativeSizes true;
    layers {{ "posts.*" {{ nSurfaceLayers {layers}; }} }}
    expansionRatio 1.3; finalLayerThickness 0.4; minThickness 0.05; nGrow 0;
    featureAngle 130; slipFeatureAngle 30; nRelaxIter 3; nSmoothSurfaceNormals 1; nSmoothNormals 3; nSmoothThickness 10;
    maxFaceThicknessRatio 0.5; maxThicknessToMedialRatio 0.3; minMedialAxisAngle 90; nBufferCellsNoExtrude 0; nLayerIter 50;
}}
meshQualityControls
{{
    maxNonOrtho 65; maxBoundarySkewness 20; maxInternalSkewness 4; maxConcave 80; minVol 1e-20; minTetQuality 1e-15;
    minArea -1; minTwist 0.02; minDeterminant 0.001; minFaceWeight 0.05; minVolRatio 0.01; minTriangleTwist -1;
    nSmoothScale 4; errorReduction 0.75;
}}
mergeTolerance 1e-6;
"""


def dimple_blocks(P, G, r, n_long, n_short, nr, ng, first_gap, first_post):
    """Structured dimple cell: x across the flow (W = P*sqrt(3)), y across the gap (0 = vessel, G = sheet), z along the
    flow (2P). The plane is a checkerboard of 2 x 4 tiles (W/2 by P/2); four tiles hold a weld post of radius r at their
    centre, meshed as an O-grid of four blocks, and four are single blocks. Every block is extruded across the gap with
    the same two-sided grading (first cell `first_gap` at both walls); O-grid blocks are graded towards the post
    (first cell `first_post`)."""
    W, L = P * math.sqrt(3), 2 * P
    a, b = W / 4, P / 4                                   # half sizes of a tile
    verts, vid = [], {}

    def V(x, y, z):
        k = (round(x, 10), round(y, 10), round(z, 10))
        if k not in vid: vid[k] = len(verts); verts.append(k)
        return vid[k]

    gy = two_sided(G, ng, first_gap)
    rad_len = math.hypot(a, b) - r
    gr = seg_grading(min(a, b) - r, nr, first_post)[0]   # dense at the post, read outward
    hexes, arcs, faces = [], [], {"vessel": [], "sheet": [], "posts": [], "inlet": [], "outlet": [], "side0": [], "side1": []}

    def bface(i0, i1, i2, i3):
        return f"({i0} {i1} {i2} {i3})"

    def classify(quad_xyz, quad_ids):
        xs = [q[0] for q in quad_xyz]; ys = [q[1] for q in quad_xyz]; zs = [q[2] for q in quad_xyz]
        if all(abs(y) < 1e-8 for y in ys): return "vessel"
        if all(abs(y - G) < 1e-8 for y in ys): return "sheet"
        if all(abs(z) < 1e-8 for z in zs): return "inlet"
        if all(abs(z - L) < 1e-8 for z in zs): return "outlet"
        if all(abs(x) < 1e-8 for x in xs): return "side0"
        if all(abs(x - W) < 1e-8 for x in xs): return "side1"
        return None

    def add_hex(p2d, ncell, grad, post_face=None):
        """p2d: four (x, z) corners counter-clockwise seen from +y... ordered v0..v3 in the x-z plane; the hex is v0..v3
        at y = 0 and v4..v7 at y = G. ncell = (n1, n2) along v0->v1 and v0->v3; grad = (g1, g2) along those directions
        as (edge v0v1 & v3v2 spec, edge v0v3 & v1v2 spec)."""
        lo = [V(x, 0.0, z) for x, z in p2d]; hi = [V(x, G, z) for x, z in p2d]
        ids = lo + hi
        g1a, g1b, g2a, g2b = grad
        # edgeGrading order: dir1 edges (0-1, 3-2, 7-6, 4-5), dir2 (0-3, 1-2, 5-6, 4-7), dir3 (0-4, 1-5, 2-6, 3-7)
        eg = f"{g1a} {g1b} {g1b} {g1a} {g2a} {g2b} {g2b} {g2a} {gy} {gy} {gy} {gy}"
        hexes.append(f"hex ({' '.join(map(str, ids))}) ({ncell[0]} {ncell[1]} {ng}) edgeGrading ({eg})")
        # boundary faces of this hex (each as 4 vertex ids, outward order not required by blockMesh)
        fdefs = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        for fd in fdefs:
            q = [ids[i] for i in fd]; qx = [verts[i] for i in q]
            c = classify(qx, q)
            if c: faces[c].append(bface(*q))
        if post_face is not None:
            fd = fdefs[post_face]; faces["posts"].append(bface(*[ids[i] for i in fd]))

    tiles = [(ix, iz) for iz in range(4) for ix in range(2)]
    for ix, iz in tiles:
        cx, cz = a + ix * 2 * a, b + iz * 2 * b
        has_post = (ix + iz) % 2 == 0                      # posts at (W/4, P/4), (3W/4, 3P/4), ... : a checkerboard
        corners = [(cx - a, cz - b), (cx + a, cz - b), (cx + a, cz + b), (cx - a, cz + b)]
        if not has_post:
            add_hex([corners[0], corners[3], corners[2], corners[1]], (n_short, n_long), ("1", "1", "1", "1"))   # right-handed with dir3 = +y
            continue
        th = math.atan2(b, a)
        angs = [math.pi + th, -th, th, math.pi - th]       # circle points towards the four corners
        C = [(cx + r * math.cos(t), cz + r * math.sin(t)) for t in angs]
        # each block: v0 v1 on the circle (dir1 tangential), v3 v2 on the tile edge; dir2 radial from the post outward
        quads = [((C[0], C[1], corners[1], corners[0]), (n_long, nr)),     # bottom: circle bottom arc -> tile bottom edge
                 ((C[1], C[2], corners[2], corners[1]), (n_short, nr)),    # right
                 ((C[2], C[3], corners[3], corners[2]), (n_long, nr)),     # top
                 ((C[3], C[0], corners[0], corners[3]), (n_short, nr))]    # left
        for (q, ncell) in quads:
            # dir2 runs v0 -> v3 (circle -> edge): first cell at the post, so the expansion is the forward spec
            add_hex(list(q), ncell, ("1", "1", gr, gr), post_face=2)
        for k in range(4):
            t0, t1 = angs[k], angs[(k + 1) % 4]
            if t1 < t0: t1 += 2 * math.pi
            tm = 0.5 * (t0 + t1)
            mx, mz = cx + r * math.cos(tm), cz + r * math.sin(tm)
            for y in (0.0, G):
                i0 = V(C[k][0], y, C[k][1]); i1 = V(C[(k + 1) % 4][0], y, C[(k + 1) % 4][1])
                arcs.append(f"arc {i0} {i1} ({mx:.10g} {y:.10g} {mz:.10g})")
    bnd = "\n"
    for name, typ in (("inlet0", "patch"), ("outlet0", "patch"), ("side0p", "patch"), ("side1p", "patch"),
                      ("vessel", "wall"), ("sheet", "wall"), ("posts", "wall")):
        key = {"inlet0": "inlet", "outlet0": "outlet", "side0p": "side0", "side1p": "side1"}.get(name, name)
        bnd += f"    {name}\n    {{\n        type {typ};\n        faces ({' '.join(faces[key])});\n    }}\n"
    s = HEAD + "convertToMeters 1;\n\nvertices\n(\n" + "".join(f"    ({x:.10g} {y:.10g} {z:.10g})\n" for x, y, z in verts) + ");\n\n"
    s += "blocks\n(\n" + "".join(f"    {h}\n" for h in hexes) + ");\n\nedges\n(\n" + "".join(f"    {e}\n" for e in arcs) + ");\n\n"
    s += "boundary\n(" + bnd + ");\n\nmergePatchPairs\n(\n);\n"
    return s


def gr_forward(spec):
    """A one-segment expansion spec: blockMesh reads it from v0 to v1, i.e. dense at the start when below 1."""
    return f"{1 / float(spec):.6g}" if not spec.startswith("((") else reverse(spec)


def create_patch_dict(W, L):
    """Pair the inlet/outlet and side faces of the dimple cell as cyclic patches (geometric matching)."""
    def pair(a, b, src, sep):
        return f"""    {{ name {a}; patchInfo {{ type cyclic; neighbourPatch {b}; transform translational; separationVector ({sep}); matchTolerance 1e-4; }}
      constructFrom patches; patches ({src}); }}
"""
    return HEAD.replace("blockMeshDict", "createPatchDict") + "pointSync false;\npatches\n(\n" + \
        pair("inlet", "outlet", "inlet0", f"0 0 {L:.10g}") + pair("outlet", "inlet", "outlet0", f"0 0 {-L:.10g}") + \
        pair("side0", "side1", "side0p", f"{W:.10g} 0 0") + pair("side1", "side0", "side1p", f"{-W:.10g} 0 0") + ");\n"
