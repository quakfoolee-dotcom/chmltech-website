"""Fit the port loss and the recovery factor of the corrected hand model to the solved cases (results.json). Straight headers with short ports only.
Usage: python3 fit.py"""
import json, os
import numpy as np
from scipy.optimize import curve_fit, minimize_scalar
import hand as H
HERE = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(f"{HERE}/results.json"))["cases"]; USE = [n for n in R if n not in ("taper", "long", "c26", "f26")]
def loss(o):
    n = int(o["n"]); xp = 100 + 60 * np.arange(n); up = np.interp(xp - o["d"] / 2 - 4, o["x"], o["cp"]); s = np.array(o["share"]); v = s * (o["D"] / o["d"]) ** 2; V = 1 - np.r_[0, np.cumsum(s)[:-1]]; return V / v, up / v ** 2
if __name__ == "__main__":
    X, Y = map(np.concatenate, zip(*[loss(R[n]) for n in USE])); f = lambda r, a, b, m: a + b * r ** m; c, _ = curve_fit(f, X, Y, p0=(1.75, .6, 1.3), sigma=Y); print("zeta = %.3f + %.3f r^%.3f" % tuple(c), "largest misfit %.0f%%" % (100 * max(abs(f(X, *c) / Y - 1))), len(X), "ports")
    # recovery factor: chosen so that the pressure rise from the first port to the closed end equals the solved one, five-port headers at the middle flow rate
    from scipy.optimize import brentq
    A = []
    for n in ("b26", "d85", "d7", "d6", "d5"):
        q = R[n]; g = lambda x: float(np.interp(x, q["x"], q["cp"])); rise = g(q["X"] - 8 if "X" in q else 367) - g(100 - q["d"] / 2 - 4); A.append(brentq(lambda al: H.solve(d=q["d"], U=q["U"], z0=c[0], b=c[1], m=c[2], alpha=al, beta=0., detail="rise") - rise, .1, .8)); print(n, "rise", round(rise, 3), "alpha", round(A[-1], 3))
    al = float(np.mean(A)); print("alpha %.3f" % al); kw = dict(z0=c[0], b=c[1], m=c[2], alpha=al, beta=0.)
    for n in R:
        q = R[n]
        if q["taper"]: continue
        a = dict(d=q["d"], n=int(q["n"]), L2=q["L2"], U=q["U"]); s, P = H.solve(**a, **kw, detail=True); t, T = H.solve(**a, detail=True); h = H.RHO / 2 * q["U"] ** 2; print(f"{n:6s} AR {q['AR']:.2f} spread CFD {q['spread']:.3f} fitted {H.spread(s):.3f} textbook {H.spread(t):.3f} | pressure CFD {q['cp1']:.2f} fitted {P/h:.2f} textbook {T/h:.2f}")
