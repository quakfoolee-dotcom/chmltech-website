#!/usr/bin/env python3
"""Steady-state mass balances M1 to M7 (kmol/h). Writes out/M1.json ... out/M7.json.

Each problem is reduced to its unit balances, solved in closed form or with a
root finder, and then checked componentwise before the JSON is written.
"""
import json
import os

import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
TOL = 1e-6


def rnd(x):
    return None if x is None else round(float(x), 6)


def write(name, fully, streams, results, open_q):
    doc = {
        "problem": name,
        "fully_specified": fully,
        "streams": {s: {k: rnd(v) for k, v in c.items()} for s, c in streams.items()},
        "results": {k: rnd(v) for k, v in results.items()},
        "open_questions": open_q,
    }
    with open(os.path.join(OUT, f"{name}.json"), "w") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")


def check(label, lhs, rhs):
    assert abs(lhs - rhs) < TOL * max(1.0, abs(rhs)), f"{label}: {lhs} != {rhs}"


# ---------------------------------------------------------------- M1
def m1():
    # Reactor: A3 = 0.7 A2, B3 = 0.3 A2. Recycle A5 = 0.97 A3 (pure A).
    # Mixer: A2 = 100 + A5.
    A2 = 100.0 / (1 - 0.97 * 0.7)
    A3, B3 = 0.7 * A2, 0.3 * A2
    A5 = 0.97 * A3
    A4, B4 = 0.03 * A3, B3
    check("M1 mixer A", A2, 100 + A5)
    check("M1 product total", A4 + B4, 100.0)

    streams = {
        "S1": {"A": 100.0, "B": 0.0},
        "S2": {"A": A2, "B": 0.0},
        "S3": {"A": A3, "B": B3},
        "S4": {"A": A4, "B": B4},
        "S5": {"A": A5, "B": 0.0},
    }
    results = {
        "S2_total": A2,
        "S5_total": A5,
        "S4_xB": B4 / (A4 + B4),
        "overall_conversion_A": (100.0 - A4) / 100.0,
    }
    write("M1", True, streams, results, [])


# ---------------------------------------------------------------- M2
def m2():
    # Reactor: A3 = 0.75 A2, B3 = 0.25 A2, I3 = I2. Liquid S4 = B3.
    # Gas S5 = A3 + I3. Purge removes the fresh inert: p * I5 = 2, I5 = I2.
    # Target: I2 = 0.10 * S2 = 0.10 (A2 + I2)  ->  I2 = A2 / 9.
    # A balance: A2 = 98 + (1 - p) * 0.75 A2, with p = 2 / I2 = 18 / A2.
    A2 = (98.0 - 0.75 * 18.0) / (1 - 0.75)
    I2 = A2 / 9.0
    p = 2.0 / I2
    A3, B3, I3 = 0.75 * A2, 0.25 * A2, I2
    A5, I5 = A3, I3
    A6, I6 = p * A5, p * I5
    A7, I7 = (1 - p) * A5, (1 - p) * I5
    check("M2 mixer A", A2, 98 + A7)
    check("M2 mixer I", I2, 2 + I7)
    check("M2 I target", I2 / (A2 + I2), 0.10)
    check("M2 purge I", I6, 2.0)

    streams = {
        "S1": {"A": 98.0, "B": 0.0, "I": 2.0},
        "S2": {"A": A2, "B": 0.0, "I": I2},
        "S3": {"A": A3, "B": B3, "I": I3},
        "S4": {"A": 0.0, "B": B3, "I": 0.0},
        "S5": {"A": A5, "B": 0.0, "I": I5},
        "S6": {"A": A6, "B": 0.0, "I": I6},
        "S7": {"A": A7, "B": 0.0, "I": I7},
    }
    results = {
        "purge_fraction": p,
        "S2_total": A2 + I2,
        "S6_total": A6 + I6,
        "S4_total": B3,
        "overall_conversion_A": (98.0 - A6) / 98.0,
    }
    write("M2", True, streams, results, [])


# ---------------------------------------------------------------- M3
def m3():
    # Reactor: A3 = 0.6 A2. B present = B2 + 0.4 A2; 10 % of it goes to C.
    # C-101: S6 = 99 % A3 and 1 % B3 (no C); S4 = the rest, with all C.
    # C-102: S5 = all A4 and 97 % B4 (no C); S7 = rest of B and all C.
    # X-101: S9 = 0.4 S7 (recycle), S8 = 0.6 S7 (waste).
    A2 = 100.0 / (1 - 0.99 * 0.6)
    A3 = 0.6 * A2
    # B2 = B6 + B9 = (0.01 + 0.4 * 0.03 * 0.99) * B3 = k * B3, with B3 = 0.9 Bp
    k = 0.01 + 0.4 * (0.03 * 0.99)
    Bp = 0.4 * A2 / (1 - 0.9 * k)          # Bp = B2 + 0.4 A2
    B3 = 0.9 * Bp
    # C: C2 = C9 = 0.4 C3 and C3 = C2 + 0.1 Bp  ->  C3 = Bp / 6
    C3 = Bp / 6.0
    C2 = 0.4 * C3
    B2 = k * B3
    A6, B6, C6 = 0.99 * A3, 0.01 * B3, 0.0
    A4, B4, C4 = 0.01 * A3, 0.99 * B3, C3
    A5, B5, C5 = A4, 0.97 * B4, 0.0
    A7, B7, C7 = 0.0, 0.03 * B4, C4
    A9, B9, C9 = 0.0, 0.4 * B7, 0.4 * C7
    A8, B8, C8 = 0.0, 0.6 * B7, 0.6 * C7
    S1 = (100.0, 0.0, 0.0)
    S2 = (A2, B2, C2)

    check("M3 mixer A", A2, S1[0] + A6 + A9)
    check("M3 mixer B", B2, B6 + B9)
    check("M3 mixer C", C2, C6 + C9)
    check("M3 reactor B", B3, Bp - 0.1 * Bp)
    check("M3 reactor C", C3, C2 + 0.1 * Bp)
    check("M3 S3 B split", B3, B6 + B4)
    check("M3 S4 B split", B4, B5 + B7)
    check("M3 S7 B split", B7, B8 + B9)
    check("M3 S7 C split", C7, C8 + C9)

    streams = {
        "S1": {"A": 100.0, "B": 0.0, "C": 0.0},
        "S2": {"A": A2, "B": B2, "C": C2},
        "S3": {"A": A3, "B": B3, "C": C3},
        "S4": {"A": A4, "B": B4, "C": C4},
        "S5": {"A": A5, "B": B5, "C": C5},
        "S6": {"A": A6, "B": B6, "C": C6},
        "S7": {"A": A7, "B": B7, "C": C7},
        "S8": {"A": A8, "B": B8, "C": C8},
        "S9": {"A": A9, "B": B9, "C": C9},
    }
    results = {
        "S2_total": A2 + B2 + C2,
        "S6_total": A6 + B6 + C6,
        "S9_total": B9 + C9,
        "S5_B": B5,
        "S5_xB": B5 / (A5 + B5 + C5),
        "yield_B": B5 / S1[0],
    }
    write("M3", True, streams, results, [])


# ---------------------------------------------------------------- M4
def m4():
    z = {"C3": 0.30, "nC4": 0.45, "nC5": 0.25}
    K = {"C3": 3.0, "nC4": 1.0, "nC5": 0.35}
    F = 100.0

    def rr(psi):
        return sum(z[i] * (K[i] - 1) / (1 + psi * (K[i] - 1)) for i in z)

    psi = brentq(rr, 0.0, 1.0, xtol=1e-14)
    x = {i: z[i] / (1 + psi * (K[i] - 1)) for i in z}
    y = {i: K[i] * x[i] for i in z}
    V, L = psi * F, (1 - psi) * F
    check("M4 sum x", sum(x.values()), 1.0)
    check("M4 sum y", sum(y.values()), 1.0)
    for i in z:
        check(f"M4 component {i}", F * z[i], V * y[i] + L * x[i])

    streams = {
        "S1": {i: F * z[i] for i in z},
        "S2": {i: V * y[i] for i in z},
        "S3": {i: L * x[i] for i in z},
    }
    results = {
        "V_over_F": V / F,
        "S2_total": V,
        "S2_y_C3": y["C3"],
        "S3_x_nC5": x["nC5"],
    }
    write("M4", True, streams, results, [])


# ---------------------------------------------------------------- M5
def m5():
    # Fresh gas: H2 742.5, N2 247.5, Ar 3, CH4 7.
    # Converter: N2 consumed = 0.18 n, H2 consumed = 0.54 n, NH3 formed = 0.36 n.
    # Purge: Ar and CH4 leave only in the purge, so Ar + CH4 in S5 = 10 / p.
    # Unknowns: p (purge fraction), n = N2 in S2, h = H2 in S2, a = NH3 in S2.
    def model(p):
        n = 247.5 / (0.18 + 0.82 * p)            # N2 balance
        h = (742.5 - 0.54 * n * (1 - p)) / p     # H2 balance
        inert = 10.0 / p                         # Ar + CH4 in S2 and S5
        S5 = (h + 0.28 * n + inert) / 0.98       # NH3 is 2 mol% of S5
        a = 0.02 * (1 - p) * S5                  # NH3 in recycle
        S2 = h + n + a + inert
        return n, h, a, inert, S5, S2

    def F(p):
        n, h, a, inert, S5, S2 = model(p)
        return inert - 0.12 * S2                 # Ar + CH4 = 12 mol% of S2

    grid = np.logspace(-4, np.log10(0.99), 400)
    vals = [F(g) for g in grid]
    root = None
    for lo, hi, flo, fhi in zip(grid[:-1], grid[1:], vals[:-1], vals[1:]):
        if np.sign(flo) != np.sign(fhi):
            root = brentq(F, lo, hi, xtol=1e-14)
            break
    assert root is not None, "no purge fraction found"
    p = root
    n, h, a, inert, S5, S2 = model(p)

    S2c = {"H2": h, "N2": n, "NH3": a, "Ar": 3.0 / p, "CH4": 7.0 / p}
    S3c = {"H2": h - 0.54 * n, "N2": 0.82 * n, "NH3": a + 0.36 * n,
           "Ar": 3.0 / p, "CH4": 7.0 / p}
    S5c = {"H2": h - 0.54 * n, "N2": 0.82 * n, "NH3": 0.02 * S5,
           "Ar": 3.0 / p, "CH4": 7.0 / p}
    S4c = {"H2": 0.0, "N2": 0.0, "NH3": S3c["NH3"] - S5c["NH3"], "Ar": 0.0, "CH4": 0.0}
    S1c = {"H2": 742.5, "N2": 247.5, "NH3": 0.0, "Ar": 3.0, "CH4": 7.0}
    S6c = {k: p * v for k, v in S5c.items()}
    S7c = {k: (1 - p) * v for k, v in S5c.items()}

    for k in S1c:
        check(f"M5 mixer {k}", S2c[k], S1c[k] + S7c[k])
        check(f"M5 separator {k}", S3c[k], S4c[k] + S5c[k])
        check(f"M5 split {k}", S5c[k], S6c[k] + S7c[k])
    check("M5 inert in S2", S2c["Ar"] + S2c["CH4"], 0.12 * sum(S2c.values()))
    check("M5 S2 total", sum(S2c.values()), S2)

    streams = {"S1": S1c, "S2": S2c, "S3": S3c, "S4": S4c,
               "S5": S5c, "S6": S6c, "S7": S7c}
    results = {
        "purge_fraction": p,
        "S2_total": S2,
        "S7_total": sum(S7c.values()),
        "S4_NH3": S4c["NH3"],
        "S6_total": sum(S6c.values()),
        "overall_conversion_N2": (247.5 - S6c["N2"]) / 247.5,
    }
    write("M5", True, streams, results, [])


# ---------------------------------------------------------------- M6
def m6():
    # Reactions: R1 CO + 2H2 -> CH3OH (extent 0.30 CO in S2),
    #            R2 CO2 + 3H2 -> CH3OH + H2O (extent 0.15 CO2 in S2).
    # Recycle S7 = 0.96 S5, purge S6 = 0.04 S5, S5 = gas (H2, CO, CO2, CH4).
    c = 200.0 / (1 - 0.7 * 0.96)             # CO in S2
    d = 70.0 / (1 - 0.85 * 0.96)             # CO2 in S2
    m = 30.0 / (1 - 0.96)                    # CH4 in S2 (inert)
    h = (700.0 - 0.96 * 0.6 * c - 0.96 * 0.45 * d) / (1 - 0.96)   # H2 in S2

    e1, e2 = 0.3 * c, 0.15 * d               # extents of R1 and R2
    S1c = {"H2": 700.0, "CO": 200.0, "CO2": 70.0, "CH3OH": 0.0, "H2O": 0.0, "CH4": 30.0}
    S2c = {"H2": h, "CO": c, "CO2": d, "CH3OH": 0.0, "H2O": 0.0, "CH4": m}
    S3c = {"H2": h - 2 * e1 - 3 * e2, "CO": c - e1, "CO2": d - e2,
           "CH3OH": e1 + e2, "H2O": e2, "CH4": m}
    S4c = {"H2": 0.0, "CO": 0.0, "CO2": 0.0, "CH3OH": e1 + e2, "H2O": e2, "CH4": 0.0}
    S5c = {"H2": S3c["H2"], "CO": S3c["CO"], "CO2": S3c["CO2"],
           "CH3OH": 0.0, "H2O": 0.0, "CH4": m}
    S6c = {k: 0.04 * v for k, v in S5c.items()}
    S7c = {k: 0.96 * v for k, v in S5c.items()}

    for k in S1c:
        check(f"M6 mixer {k}", S2c[k], S1c[k] + S7c[k])
        check(f"M6 separator {k}", S3c[k], S4c[k] + S5c[k])
        check(f"M6 split {k}", S5c[k], S6c[k] + S7c[k])
    check("M6 CO conversion", (c - S3c["CO"]) / c, 0.30)
    check("M6 CO2 conversion", (d - S3c["CO2"]) / d, 0.15)

    S2tot = sum(S2c.values())
    S5tot = sum(S5c.values())
    streams = {"S1": S1c, "S2": S2c, "S3": S3c, "S4": S4c,
               "S5": S5c, "S6": S6c, "S7": S7c}
    results = {
        "S2_total": S2tot,
        "S7_total": sum(S7c.values()),
        "S4_CH3OH": S4c["CH3OH"],
        "S4_H2O": S4c["H2O"],
        "S2_y_CH4": S2c["CH4"] / S2tot,
        "carbon_efficiency": S4c["CH3OH"] / (200.0 + 70.0),
    }
    write("M6", True, streams, results, [])


# ---------------------------------------------------------------- M7
def m7():
    # Same loop as M2 with A 95, I 5, 20 % conversion. The purge fraction p is
    # not fixed: every p gives a steady state, so the flows depend on p.
    #   A2 = 95 / (0.2 + 0.8 p),  I2 = I5 = 5 / p,  S4 = B3 = 0.2 A2
    #   overall_conversion_A = 0.2 / (0.2 + 0.8 p)
    streams = {
        "S1": {"A": 95.0, "B": 0.0, "I": 5.0},
        "S2": {"A": None, "B": None, "I": None},
        "S3": {"A": None, "B": None, "I": None},
        "S4": {"A": None, "B": None, "I": None},
        "S5": {"A": None, "B": None, "I": None},
        "S6": {"A": None, "B": None, "I": None},
        "S7": {"A": None, "B": None, "I": None},
    }
    results = {
        "purge_fraction": None,
        "S2_total": None,
        "S4_total": None,
        "overall_conversion_A": None,
    }
    open_q = [
        "The problem does not fix the purge fraction S6/S5. The phrase 'the purge is set so that the loop runs at steady state' does not add a condition, because every purge fraction p in (0, 1] gives a steady state.",
        "The balances hold for any p: A2 = 95/(0.2 + 0.8p), I2 = I5 = 5/p, S4 total = 0.2 A2, overall conversion of A = 0.2/(0.2 + 0.8p). All other flows follow from p.",
        "To close the problem, a purge target is needed, for example a purge fraction, or an inert mole fraction in S2 as in M2. With that target the flows can be computed.",
    ]
    write("M7", False, streams, results, open_q)


if __name__ == "__main__":
    m1()
    m2()
    m3()
    m4()
    m5()
    m6()
    m7()
    print("wrote", sorted(os.listdir(OUT)))
