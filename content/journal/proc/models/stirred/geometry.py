"""Impeller surfaces as triangulated STL (zero-thickness blades and disc), written for the full 360 deg so that a sector
mesh sees the same geometry on both of its periodic faces. Units: metres, z up, impeller turning anticlockwise seen from
above (+z). Usage: python3 geometry.py <rushton|pbt|hydrofoil> <out.stl>"""
import math, sys
import numpy as np
import reactor as R


def _quad_grid(P):
    """P[i][j] -> triangles of the grid."""
    tris = []
    ni, nj = len(P), len(P[0])
    for i in range(ni - 1):
        for j in range(nj - 1):
            a, b, c, d = P[i][j], P[i + 1][j], P[i + 1][j + 1], P[i][j + 1]
            tris += [(a, b, c), (a, c, d)]
    return tris


def er(th): return np.array([math.cos(th), math.sin(th), 0.0])
def et(th): return np.array([-math.sin(th), math.cos(th), 0.0])
EZ = np.array([0.0, 0.0, 1.0])


def rushton():
    g = R.RT; tris = []
    # disc: annulus from slightly inside the shaft to the disc radius, at z = C
    nr, nt = 12, 240
    rs = np.linspace(R.R_SHAFT * 0.8, g["disc_r"], nr)
    ts = np.linspace(0, 2 * math.pi, nt + 1)
    P = [[np.array([r * math.cos(t), r * math.sin(t), R.C]) for t in ts] for r in rs]
    tris += _quad_grid(P)
    th0 = R.BLADES["rushton"][0]
    for k in range(g["nb"]):
        th = math.radians(th0 + 360.0 * k / g["nb"])
        rr = np.linspace(g["blade_r0"], g["blade_r1"], 12); zz = np.linspace(R.C - g["w"] / 2, R.C + g["w"] / 2, 10)
        tris += _quad_grid([[r * er(th) + z * EZ for z in zz] for r in rr])
    return tris


def pbt():
    g = R.PBT; tris = []; a = math.radians(g["angle"])
    for k in range(g["nb"]):
        th = math.radians(R.BLADES["pbt"][0] + 360.0 * k / g["nb"])
        w = math.cos(a) * et(th) + math.sin(a) * EZ        # leading edge (+theta side) up: pumps down for +z rotation
        rr = np.linspace(g["r0"], g["r1"], 16); tt = np.linspace(-g["w"] / 2, g["w"] / 2, 10)
        tris += _quad_grid([[r * er(th) + t * w + R.C * EZ for t in tt] for r in rr])
    return tris


def hydrofoil_angle(r):
    """Local blade angle from the horizontal for a constant geometric pitch (deg)."""
    return math.degrees(math.atan(R.HF["pitch"] / (2 * math.pi * r)))


def hydrofoil():
    g = R.HF; tris = []
    for k in range(g["nb"]):
        th0 = math.radians(R.BLADES["hydrofoil"][0] + 360.0 * k / g["nb"])
        rr = np.linspace(g["r0"], g["r1"], 24); P = []
        for r in rr:
            phi = math.atan(g["pitch"] / (2 * math.pi * r))
            c = g["c0"] + (g["c1"] - g["c0"]) * (r - g["r0"]) / (g["r1"] - g["r0"])
            row = []
            for t in np.linspace(-c / 2, c / 2, 12):         # along the helix through the blade centre line
                th = th0 + t * math.cos(phi) / r
                row.append(r * er(th) + (R.C + t * math.sin(phi)) * EZ)
            P.append(row)
        tris += _quad_grid(P)
    return tris


def write_stl(tris, path, name):
    with open(path, "w") as f:
        f.write(f"solid {name}\n")
        for a, b, c in tris:
            n = np.cross(b - a, c - a); L = np.linalg.norm(n); n = n / L if L > 0 else n
            f.write(f" facet normal {n[0]:.6e} {n[1]:.6e} {n[2]:.6e}\n  outer loop\n")
            for p in (a, b, c): f.write(f"   vertex {p[0]:.6e} {p[1]:.6e} {p[2]:.6e}\n")
            f.write("  endloop\n endfacet\n")
        f.write(f"endsolid {name}\n")


def area(tris):
    return sum(0.5 * np.linalg.norm(np.cross(b - a, c - a)) for a, b, c in tris)


SURF = {"rushton": rushton, "pbt": pbt, "hydrofoil": hydrofoil}

if __name__ == "__main__":
    imp, out = sys.argv[1], sys.argv[2]
    t = SURF[imp](); write_stl(t, out, "impeller")
    print(imp, len(t), "triangles, one-sided area", round(area(t), 4), "m2")
