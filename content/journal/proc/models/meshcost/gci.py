"""Grid convergence index after Celik et al. (2008), J. Fluids Eng. 130(7), 078001, with their safety factor of 1.25 for
three or more meshes (Roache 1997, Annu. Rev. Fluid Mech. 29, 123-160); Roache (1994) first proposed 3, still advised
where the observed order is far below the formal order (pass fs=3). Works for unequal refinement ratios (fixed-point iteration for the observed order).
Python 3, standard library only. Used by summarise.py and shipped as the paper's appendix script."""
import math


def ratio(cells_fine, cells_coarse, dim):
    """Representative refinement ratio h_coarse / h_fine from cell counts, h = (1/N)^(1/dim)."""
    return (cells_fine / cells_coarse) ** (1.0 / dim)


def gci3(phi1, phi2, phi3, r21, r32, fs=1.25):
    """phi1 fine, phi2 medium, phi3 coarse. Returns a dict with the observed order p, the extrapolated value, the
    approximate relative change ea21, the fine-mesh GCI (relative) and flags. p is None when the changes do not shrink
    (oscillating or diverging): then no GCI is defined and the study needs another mesh."""
    e21, e32 = phi2 - phi1, phi3 - phi2
    out = dict(phi=[phi1, phi2, phi3], r21=r21, r32=r32, e21=e21, e32=e32,
               monotone=e21 * e32 > 0, ea21=abs(e21 / phi1) if phi1 else None)
    if e21 == 0 or e32 == 0:
        out.update(p=None, ext=None, gci_fine=None, converging=False); return out
    s = 1.0 if e32 / e21 > 0 else -1.0
    p = abs(math.log(abs(e32 / e21))) / math.log(r21)
    for _ in range(200):
        try:
            q = math.log((r21 ** p - s) / (r32 ** p - s))
        except ValueError:
            break
        pn = abs(math.log(abs(e32 / e21)) + q) / math.log(r21)
        if abs(pn - p) < 1e-10: p = pn; break
        p = pn
    converging = abs(e21) < abs(e32)
    if not converging or not out["monotone"]:
        out.update(p=p if out["monotone"] else None, ext=None, gci_fine=None, converging=converging); return out
    ext = (r21 ** p * phi1 - phi2) / (r21 ** p - 1)
    gci = fs * out["ea21"] / (r21 ** p - 1)
    out.update(p=p, ext=ext, gci_fine=gci, ea_ext=abs((ext - phi1) / ext), converging=True)
    return out


def order_from_errors(e_coarse, e_fine, r):
    """Observed order of accuracy from two meshes with a known true error."""
    return math.log(abs(e_coarse) / abs(e_fine)) / math.log(r)


def next_level(phi1, phi2, r21, p, r_next=None):
    """Predicted value one level finer, assuming the observed order holds (Richardson)."""
    r_next = r_next or r21
    return phi1 + (phi1 - phi2) / (r21 ** p) * (1 if r_next == r21 else (r21 / r_next) ** p)


if __name__ == "__main__":
    import sys, json
    # example: python3 gci.py fine medium coarse cells_fine cells_medium cells_coarse dim
    a = [float(x) for x in sys.argv[1:8]]
    if len(a) < 7:
        print(__doc__); print("usage: python3 gci.py phi_fine phi_medium phi_coarse N_fine N_medium N_coarse dim"); sys.exit(1)
    f1, f2, f3, n1, n2, n3, dim = a
    print(json.dumps(gci3(f1, f2, f3, ratio(n1, n2, dim), ratio(n2, n3, dim)), indent=1))
