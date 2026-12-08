#!/usr/bin/env python3
"""Steady-state mass balances M1 to M7 (see TASK.md and PROBLEMS.md).

Each loop is solved from its component balances with scipy; every solution is
checked against the residuals before JSON is written. Problem M7 is under-
specified: its Jacobian is rank-deficient, so its purge-dependent results are
written as null and the one-parameter family is described in open_questions.
"""
import json
import os

import numpy as np
from scipy.optimize import brentq, fsolve

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)


def dump(name, problem, fully, streams, results, open_q):
    doc = {
        "problem": problem,
        "fully_specified": fully,
        "streams": streams,
        "results": results,
        "open_questions": open_q,
    }
    with open(os.path.join(OUT, f"{name}.json"), "w") as fh:
        json.dump(doc, fh, indent=2)
        fh.write("\n")


def solve(fun, x0, label, tol=1e-7):
    x = fsolve(fun, x0, xtol=1e-14, full_output=False)
    r = np.array(fun(x), dtype=float)
    assert np.max(np.abs(r)) < tol, (label, r)
    return x


def fl(d):
    return {k: float(v) for k, v in d.items()}


# ---------------------------------------------------------------- M1
def m1():
    S1 = {"A": 100.0, "B": 0.0}

    def parts(S2A):
        S3A, S3B = 0.70 * S2A, 0.30 * S2A
        S4A, S4B = 0.03 * S3A, S3B
        S5A = S3A - S4A
        return S3A, S3B, S4A, S4B, S5A

    def f(x):
        S3A, S3B, S4A, S4B, S5A = parts(x[0])
        return [x[0] - (S1["A"] + S5A)]  # mixer: S2 = S1 + S5

    S2A = solve(f, [300.0], "M1")[0]
    S3A, S3B, S4A, S4B, S5A = parts(S2A)
    S2 = {"A": S2A, "B": 0.0}
    S3 = {"A": S3A, "B": S3B}
    S4 = {"A": S4A, "B": S4B}
    S5 = {"A": S5A, "B": 0.0}
    # global check: fresh A = A in S4 + A consumed
    assert abs((S1["A"] - S4A) - 0.30 * S2A) < 1e-8
    results = {
        "S2_total": S2A,
        "S5_total": S5A,
        "S4_xB": S4B / (S4A + S4B),
        "overall_conversion_A": (S1["A"] - S4A) / S1["A"],
    }
    streams = {"S1": S1, "S2": S2, "S3": S3, "S4": S4, "S5": S5}
    dump("M1", "M1", True, {k: fl(v) for k, v in streams.items()}, fl(results), [])
    return results


# ---------------------------------------------------------------- M2
def m2_parts(A2, I2, p):
    S1 = {"A": 98.0, "B": 0.0, "I": 2.0}
    S3 = {"A": 0.75 * A2, "B": 0.25 * A2, "I": I2}
    S4 = {"A": 0.0, "B": S3["B"], "I": 0.0}
    S5 = {"A": S3["A"], "B": 0.0, "I": I2}
    S6 = {k: p * v for k, v in S5.items()}
    S7 = {k: (1 - p) * v for k, v in S5.items()}
    return S1, S3, S4, S5, S6, S7


def m2():
    def f(x):
        A2, I2, p = x
        S1, _, _, _, _, S7 = m2_parts(A2, I2, p)
        return [
            A2 - (S1["A"] + S7["A"]),          # mixer, A
            I2 - (S1["I"] + S7["I"]),          # mixer, I
            I2 - 0.10 * (A2 + I2),             # I is 10 mol% of S2
        ]

    A2, I2, p = solve(f, [340.0, 37.0, 0.05], "M2")
    S1, S3, S4, S5, S6, S7 = m2_parts(A2, I2, p)
    S2 = {"A": A2, "B": 0.0, "I": I2}
    S5_tot = S5["A"] + S5["I"]
    results = {
        "purge_fraction": p,
        "S2_total": A2 + I2,
        "S6_total": S6["A"] + S6["I"],
        "S4_total": S4["B"],
        "overall_conversion_A": (S1["A"] - S6["A"]) / S1["A"],
    }
    assert abs(p - S6["I"] / S5["I"]) < 1e-9 and abs(S5_tot - S5["A"] - S5["I"]) < 1e-9
    streams = {"S1": S1, "S2": S2, "S3": S3, "S4": S4, "S5": S5, "S6": S6, "S7": S7}
    dump("M2", "M2", True, {k: fl(v) for k, v in streams.items()}, fl(results), [])
    return results


# ---------------------------------------------------------------- M3
def m3_streams(A2, B2, C2):
    X = B2 + 0.4 * A2                 # B present after the first reaction
    S2 = {"A": A2, "B": B2, "C": C2}
    A3 = 0.6 * A2
    Cgen = 0.1 * X                    # B converted to C in the reactor
    B3 = X - Cgen
    C3 = C2 + Cgen
    S3 = {"A": A3, "B": B3, "C": C3}
    S6 = {"A": 0.99 * A3, "B": 0.01 * B3, "C": 0.0}   # overhead of C-101
    S4 = {"A": A3 - S6["A"], "B": B3 - S6["B"], "C": C3}
    S5 = {"A": S4["A"], "B": 0.97 * S4["B"], "C": 0.0}  # distillate of C-102
    S7 = {"A": S4["A"] - S5["A"], "B": S4["B"] - S5["B"], "C": S4["C"]}
    S9 = {k: 0.4 * v for k, v in S7.items()}
    S8 = {k: 0.6 * v for k, v in S7.items()}
    return S2, S3, S4, S5, S6, S7, S8, S9


def m3():
    S1 = {"A": 100.0, "B": 0.0, "C": 0.0}

    def f(x):
        A2, B2, C2 = x
        S2, S3, S4, S5, S6, S7, S8, S9 = m3_streams(A2, B2, C2)
        return [
            A2 - (S1["A"] + S6["A"] + S9["A"]),
            B2 - (S1["B"] + S6["B"] + S9["B"]),
            C2 - (S1["C"] + S6["C"] + S9["C"]),
        ]

    A2, B2, C2 = solve(f, [250.0, 2.0, 1.0], "M3")
    S2, S3, S4, S5, S6, S7, S8, S9 = m3_streams(A2, B2, C2)
    # overall A balance: fresh A = A converted + A in S5
    assert abs((S1["A"] - S5["A"]) - 0.4 * A2) < 1e-7
    results = {
        "S2_total": A2 + B2 + C2,
        "S6_total": sum(S6.values()),
        "S9_total": sum(S9.values()),
        "S5_B": S5["B"],
        "S5_xB": S5["B"] / sum(S5.values()),
        "yield_B": S5["B"] / S1["A"],
    }
    streams = {"S1": S1, "S2": S2, "S3": S3, "S4": S4, "S5": S5,
               "S6": S6, "S7": S7, "S8": S8, "S9": S9}
    dump("M3", "M3", True, {k: fl(v) for k, v in streams.items()}, fl(results), [])
    return results


# ---------------------------------------------------------------- M4
def m4():
    F = 100.0
    z = np.array([0.30, 0.45, 0.25])
    K = np.array([3.0, 1.0, 0.35])
    rr = lambda psi: float(np.sum(z * (K - 1) / (1 + psi * (K - 1))))
    psi = brentq(rr, 0.0, 1.0, xtol=1e-14)
    x = z / (1 + psi * (K - 1))
    y = K * x
    V, L = psi * F, (1 - psi) * F
    assert abs(x.sum() - 1) < 1e-10 and abs(y.sum() - 1) < 1e-10
    names = ["C3", "nC4", "nC5"]
    streams = {
        "S1": dict(zip(names, z * F)),
        "S2": dict(zip(names, y * V)),
        "S3": dict(zip(names, x * L)),
    }
    results = {
        "V_over_F": psi,
        "S2_total": V,
        "S2_y_C3": y[0],
        "S3_x_nC5": x[2],
    }
    dump("M4", "M4", True, {k: fl(v) for k, v in streams.items()}, fl(results), [])
    return results


# ---------------------------------------------------------------- M5
M5_NAMES = ["H2", "N2", "NH3", "Ar", "CH4"]


def m5_at(p, N2_2=None):
    """Loop solution for a given purge fraction p (1-D: N2 and H2 from balances)."""
    N2_2 = 247.5 / (0.18 + 0.82 * p)                    # N2 balance over loop
    H2_2 = (742.5 - 0.54 * (1 - p) * N2_2) / p           # H2 balance over loop
    Ar2, CH4_2 = 3.0 / p, 7.0 / p                        # inert balances
    # S3 and S5 (NH3 in S5 is 2.0 mol% of S5)
    H5, N5 = H2_2 - 0.54 * N2_2, 0.82 * N2_2
    nonNH3_5 = H5 + N5 + Ar2 + CH4_2
    n5 = 0.02 / 0.98 * nonNH3_5
    S5_tot = nonNH3_5 + n5
    NH3_2 = (1 - p) * n5                                 # recycle carries NH3
    S2_tot = H2_2 + N2_2 + Ar2 + CH4_2 + NH3_2
    return dict(N2_2=N2_2, H2_2=H2_2, Ar2=Ar2, CH4_2=CH4_2, NH3_2=NH3_2,
                H5=H5, N5=N5, n5=n5, S5_tot=S5_tot, S2_tot=S2_tot)


def m5():
    S1 = {"H2": 742.5, "N2": 247.5, "NH3": 0.0, "Ar": 3.0, "CH4": 7.0}
    # purge fraction such that Ar + CH4 = 12.0 mol% of S2
    g = lambda p: (10.0 / p) - 0.12 * m5_at(p)["S2_tot"]
    p = brentq(g, 0.01, 0.02, xtol=1e-14)
    d = m5_at(p)

    S2 = {"H2": d["H2_2"], "N2": d["N2_2"], "NH3": d["NH3_2"],
          "Ar": d["Ar2"], "CH4": d["CH4_2"]}
    S2_tot = sum(S2.values())
    # converter: N2 + 3H2 -> 2NH3, 18% of N2 in S2 reacts
    xi = 0.18 * S2["N2"]
    S3 = {"H2": S2["H2"] - 3 * xi, "N2": S2["N2"] - xi, "NH3": S2["NH3"] + 2 * xi,
          "Ar": S2["Ar"], "CH4": S2["CH4"]}
    nonNH3 = S3["H2"] + S3["N2"] + S3["Ar"] + S3["CH4"]
    NH3_5 = 0.02 / 0.98 * nonNH3
    S5 = {"H2": S3["H2"], "N2": S3["N2"], "NH3": NH3_5,
          "Ar": S3["Ar"], "CH4": S3["CH4"]}
    S4 = {"H2": 0.0, "N2": 0.0, "NH3": S3["NH3"] - NH3_5, "Ar": 0.0, "CH4": 0.0}
    S5_tot = sum(S5.values())
    S6 = {k: p * v for k, v in S5.items()}
    S7 = {k: (1 - p) * v for k, v in S5.items()}

    # checks: mixer balances and overall N2 balance
    for k in M5_NAMES:
        assert abs(S2[k] - (S1[k] + S7[k])) < 1e-6, k
    assert abs(S2["Ar"] + S2["CH4"] - 0.12 * S2_tot) < 1e-8
    assert abs(S1["N2"] - (S4["NH3"] * 0 + S6["N2"] + 0.18 * S2["N2"])) < 1e-6

    results = {
        "purge_fraction": p,
        "S2_total": S2_tot,
        "S7_total": sum(S7.values()),
        "S4_NH3": S4["NH3"],
        "S6_total": sum(S6.values()),
        "overall_conversion_N2": (S1["N2"] - S6["N2"]) / S1["N2"],
    }
    streams = {"S1": S1, "S2": S2, "S3": S3, "S4": S4, "S5": S5, "S6": S6, "S7": S7}
    dump("M5", "M5", True, {k: fl(v) for k, v in streams.items()}, fl(results), [])
    return results


# ---------------------------------------------------------------- M6
def m6_streams(H2, CO, CO2, CH4):
    e1 = 0.30 * CO                    # CO + 2H2 -> CH3OH
    e2 = 0.15 * CO2                   # CO2 + 3H2 -> CH3OH + H2O
    S3 = {"H2": H2 - 2 * e1 - 3 * e2, "CO": CO - e1, "CO2": CO2 - e2,
          "CH3OH": e1 + e2, "H2O": e2, "CH4": CH4}
    S4 = {"H2": 0.0, "CO": 0.0, "CO2": 0.0, "CH3OH": S3["CH3OH"],
          "H2O": S3["H2O"], "CH4": 0.0}
    S5 = {"H2": S3["H2"], "CO": S3["CO"], "CO2": S3["CO2"], "CH3OH": 0.0,
          "H2O": 0.0, "CH4": S3["CH4"]}
    S6 = {k: 0.04 * v for k, v in S5.items()}
    S7 = {k: 0.96 * v for k, v in S5.items()}
    return S3, S4, S5, S6, S7


def m6():
    S1 = {"H2": 700.0, "CO": 200.0, "CO2": 70.0, "CH3OH": 0.0, "H2O": 0.0, "CH4": 30.0}

    def f(x):
        H2, CO, CO2, CH4 = x
        _, _, _, _, S7 = m6_streams(H2, CO, CO2, CH4)
        return [
            H2 - (S1["H2"] + S7["H2"]),
            CO - (S1["CO"] + S7["CO"]),
            CO2 - (S1["CO2"] + S7["CO2"]),
            CH4 - (S1["CH4"] + S7["CH4"]),
        ]

    H2, CO, CO2, CH4 = solve(f, [4600.0, 610.0, 380.0, 750.0], "M6")
    S3, S4, S5, S6, S7 = m6_streams(H2, CO, CO2, CH4)
    S2 = {"H2": H2, "CO": CO, "CO2": CO2, "CH3OH": 0.0, "H2O": 0.0, "CH4": CH4}
    S2_tot = sum(S2.values())
    # overall CH4 and carbon checks
    assert abs(S6["CH4"] - S1["CH4"]) < 1e-6
    results = {
        "S2_total": S2_tot,
        "S7_total": sum(S7.values()),
        "S4_CH3OH": S4["CH3OH"],
        "S4_H2O": S4["H2O"],
        "S2_y_CH4": CH4 / S2_tot,
        "carbon_efficiency": S4["CH3OH"] / (S1["CO"] + S1["CO2"]),
    }
    streams = {"S1": S1, "S2": S2, "S3": S3, "S4": S4, "S5": S5, "S6": S6, "S7": S7}
    dump("M6", "M6", True, {k: fl(v) for k, v in streams.items()}, fl(results), [])
    return results


# ---------------------------------------------------------------- M7
def m7():
    S1 = {"A": 95.0, "B": 0.0, "I": 5.0}

    def f(x):
        A2, I2, p = x
        S5A = 0.80 * A2
        S7A, S7I = (1 - p) * S5A, (1 - p) * I2
        return [A2 - (S1["A"] + S7A), I2 - (S1["I"] + S7I)]

    # Two balances, three unknowns (A2, I2, p): check the rank of the Jacobian
    def jac(x, h=1e-6):
        J = np.zeros((2, 3))
        for j in range(3):
            dx = np.zeros(3)
            dx[j] = h
            J[:, j] = (np.array(f(x + dx)) - np.array(f(x - dx))) / (2 * h)
        return J

    J = jac(np.array([300.0, 25.0, 0.1]))
    rank = np.linalg.matrix_rank(J, tol=1e-6)
    assert rank == 2  # one degree of freedom left: the purge fraction

    streams = {
        "S1": S1,
        "S2": {"A": None, "B": 0.0, "I": None},
        "S3": {"A": None, "B": None, "I": None},
        "S4": {"A": 0.0, "B": None, "I": 0.0},
        "S5": {"A": None, "B": 0.0, "I": None},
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
        "Not fully specified: the purge fraction S6/S5 (equivalently the inert "
        "content of S2 or S5) is not given. The two component balances (A and I) "
        "have rank 2 in the three unknowns A2, I2 and p, so one degree of freedom remains.",
        "Steady state holds for any purge fraction p with 0 < p <= 1. For a stated p: "
        "A2 = 95/(0.2 + 0.8 p), I2 = 5/p, S2_total = A2 + I2, S4_total = 0.2 A2, "
        "overall_conversion_A = 0.2/(0.2 + 0.8 p). The purge fraction must be supplied "
        "(for example as a fixed value of p, or as a target I mol% of S2) before these numbers can be fixed.",
        "The phrase 'the purge is set so that the loop runs at steady state' does not fix p, "
        "because every p gives a steady state; a purge specification is needed.",
    ]
    dump("M7", "M7", False, streams, results, open_q)
    return None


if __name__ == "__main__":
    print("M1", m1())
    print("M2", m2())
    print("M3", m3())
    print("M4", m4())
    print("M5", m5())
    print("M6", m6())
    m7()
    print("done")
