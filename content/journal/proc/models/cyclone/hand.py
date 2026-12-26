"""Textbook methods for the pressure drop, swirl velocity and cut size of a reverse-flow cyclone. Lengths are ratios to D."""
import math
A, B_, DE, S, HC, H, BB = .5, .2, .5, .5, 1.5, 4.0, .375       # Stairmand high-efficiency: inlet height, width, outlet dia, finder length, cylinder, total height, dust outlet
def area(D):   # inside wall area seen by the gas: roof ring, cylinder, cone, outside of the vortex finder
    return math.pi * D * D * ((1 - DE ** 2) / 4 + HC + (1 + BB) / 2 * math.sqrt((H - HC) ** 2 + ((1 - BB) / 2) ** 2) + DE * S)
def euler(D=.29, G=.005):
    AR = area(D) / (A * B_ * D * D); r = DE / (2 * (1 - B_)); ph = (-math.sqrt(r) + math.sqrt(r + 4 * G * AR)) / (2 * G * AR); w = A * B_ / DE ** 2
    return {"Shepherd and Lapple": 16 * w, "Casal and Martinez": 11.3 * w * w + 2.33, "Ramachandran et al.": 20 * w * (S / (H * HC * BB)) ** (1 / 3), "Stairmand": 1 + 2 * ph * ph * (2 * (1 - B_) / DE - 1) + 2 * (4 * w / math.pi) ** 2}
def barth(U, D=.29, rho=1.2, mu=1.807e-5, f=.005):
    """Swirl at the edge of the core (radius De/2) and pressure drop by the Barth / Muschelknautz method for clean gas."""
    R, Rx, Q = D / 2, DE * D / 2, U * A * B_ * D * D; xi = B_ * D / R; al = (1 - math.sqrt(1 + 4 * ((xi / 2) ** 2 - xi / 2) * math.sqrt(1 - (1 - xi ** 2) * (2 * xi - xi ** 2)))) / xi
    vw = U * (R - B_ * D / 2) / (al * R); AR = area(D); vcs = vw * (R / Rx) / (1 + f * AR * vw * math.sqrt(R / Rx) / (2 * Q)); vx = Q / (math.pi * Rx ** 2)
    body = f * AR * rho * (vw * vcs) ** 1.5 / (2 * .9 * Q); x = (2 + (vcs / vx) ** 2 + 3 * (vcs / vx) ** (4 / 3)) * rho * vx ** 2 / 2; q = rho * U * U / 2
    HS = ((H - HC) * (1 - DE) / (1 - BB) + HC - S) * D
    return dict(alpha=al, vw=vw / U, vcs=vcs / U, vx=vx / U, Eu=(body + x) / q, Eu_body=body / q, Eu_x=x / q, HS=HS, Q=Q)
def stk(d, U, D=.29, rp=2740., mu=1.807e-5): return rp * d * d * U / (18 * mu * D)
def d_of(st, U, D=.29, rp=2740., mu=1.807e-5): return math.sqrt(18 * mu * D * st / (rp * U))
def cut(U, D=.29, rp=2740., mu=1.807e-5, f=.005):
    N = (HC + (H - HC) / 2) / A; b = barth(U, D, mu=mu, f=f); v = b["vcs"] * U
    return {"Lapple": math.sqrt(9 * mu * B_ * D / (2 * math.pi * N * U * rp)), "Barth": math.sqrt(9 * mu * b["Q"] / (math.pi * b["HS"] * rp * v * v))}
def cut_from_swirl(v, U, D=.29, rp=2740., mu=1.807e-5):
    """Barth's force balance at the edge of the core with any swirl v (in units of U): drag of the inflowing gas = centrifugal force."""
    b = barth(U, D, mu=mu); return math.sqrt(9 * mu * b["Q"] / (math.pi * b["HS"] * rp * (v * U) ** 2))
if __name__ == "__main__":
    U = 16.1; q = .6 * U * U; print({k: (round(v, 2), round(v * q)) for k, v in euler().items()}); b = barth(U); print({k: round(v, 3) for k, v in b.items()}, "Pa", b["Eu"] * q, "measured Eu", 773.1 / q)
    for k, v in cut(U).items(): print(k, v * 1e6, "um Stk50 %.2e" % stk(v, U))
    print("published prediction (Derksen 2003), um", [d_of(s, U) * 1e6 for s in (1.1e-3, 1.5e-3)])
