"""Half-pipe jacket channel on a refinement ladder for the accuracy-per-hour study (Chmltech Online Journal, Vol. 106, Issue 31).

Reuses the Issue 26 jacket model unchanged (models/jacket: case.py, meshes.py, run.py, post.py, thermal.py): a periodic
slice of the 3 in. Sch 10S half-pipe coil, simpleFoam with wall-resolved k-omega SST, temperature solved afterwards as a
periodic fully developed field. Issue 26 refined by sqrt(2) per level in every direction, first cell included; here the
same ladder is extended one level coarser and one finer, and a second ladder holds the in-plane mesh at level L1 while
only the first-cell height changes, to separate the two effects.

  hp_L<k>  : Issue 26 level k (k = m1 for -1, 0 = coarse, 1 = medium, 2 = fine, 3, 4); in-plane cells and first cell
             both refined by sqrt(2)^k
  hp_W<a>  : in-plane mesh of level L1, first cell 6e-6 m / sqrt(2)^a  (a = 0..4); the cell growth rate rises as the
             first cell shrinks, because the cell counts are fixed
  hp_G<a>  : the same first cells, but the cell-to-cell growth rate held at level L1's, so cells are added near the walls
             (a = 1 is level L1 itself)

Usage:  python3 halfpipe.py run <name> [...]     (resumable; uses models/jacket/run.py's stopping rule)
        python3 halfpipe.py write <name> <dir>   (case files only, for the desktop package)
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
JK = os.path.abspath(os.path.join(HERE, "..", "jacket"))
sys.path.insert(0, JK)
import case as C, meshes as M, jacket as J, run as R

CASES = os.path.join(HERE, "cases")


def lev(k):
    return -1 if k == "m1" else int(k)


def n_for(length, first, r):
    """Number of cells of a geometric progression with growth r, first cell `first`, filling `length`."""
    return max(1, round(math.log(1 + length * (r - 1) / first) / math.log(r)))


def spec(name):
    kind, k = name[3], name[4:]
    if kind == "G":   # first-cell ladder at a fixed growth rate: the L1 mesh's growth, cells added near the walls
        R0 = J.HP_R
        f1 = 6e-6 / math.sqrt(2)
        ry, rr = M.growth(0.6 * R0, 57, f1), M.growth(0.55 * R0, 45, f1)
        first = 6e-6 / math.sqrt(2) ** int(k)
        nc, ny, nr = 28, n_for(0.6 * R0, first, ry), n_for(0.55 * R0, first, rr)
        d = J.geometry()["halfpipe"]; L, nz = 0.02, 4
        bm = M.halfdisc(R0, L, nz, nc, ny, nr, first, {"flat": ("vessel", "wall"), "arc": ("pipewall", "wall")}, 0)
        return dict(family="halfpipe", level=name, ub=d["v"], dh=d["Dh"], L=L, blockMesh=bm, heated=["vessel"], adiabatic=["pipewall"],
                    sym=[], cyclic=[], first=first, heated_area_per_length=2 * R0, flow_area=math.pi * R0 ** 2 / 2, n_plane=[nc, ny, nr],
                    growth=[M.growth(0.6 * R0, ny, first), M.growth(0.55 * R0, nr, first)])
    s_plane = math.sqrt(2) ** (lev(k) if kind == "L" else 1)
    s_first = math.sqrt(2) ** (lev(k) if kind == "L" else int(k))
    R0, d = J.HP_R, J.geometry()["halfpipe"]
    L, nz = 0.02, 4
    nc, ny, nr = round(20 * s_plane), round(40 * s_plane), round(32 * s_plane)
    first = 6e-6 / s_first
    patches = {"flat": ("vessel", "wall"), "arc": ("pipewall", "wall")}
    bm = M.halfdisc(R0, L, nz, nc, ny, nr, first, patches, 0)
    return dict(family="halfpipe", level=name, ub=d["v"], dh=d["Dh"], L=L, blockMesh=bm, heated=["vessel"],
                adiabatic=["pipewall"], sym=[], cyclic=[], first=first, heated_area_per_length=2 * R0,
                flow_area=math.pi * R0 ** 2 / 2, n_plane=[nc, ny, nr])


def run(name, d=None):
    d = d or os.path.join(CASES, name)
    if not os.path.exists(os.path.join(d, "case.json")):
        C.write(d, spec(name))
    st = os.path.join(d, "status.json")
    if os.path.exists(st) and json.load(open(st)).get("converged"): return json.load(open(st))
    R.main(d, 1e9)
    return json.load(open(st))


if __name__ == "__main__":
    cmd, names = sys.argv[1], sys.argv[2:]
    if cmd == "write":
        C.write(names[1], spec(names[0])); print(names[1])
    else:
        for nm in names: print(nm, json.dumps(run(nm)), flush=True)
