"""Steady-state mass balances M8 to M12 (kmol/h). Writes out/M8.json ... out/M12.json."""
import json
import os

import numpy as np
from scipy.optimize import brentq, fsolve

BASE = "/tmp/mebrunB/code/haiku_r1"
OUT = os.path.join(BASE, "out")


def write_json(problem, fully_specified, streams, results, open_questions):
    def clean(v):
        return None if v is None else float(v)

    obj = {
        "problem": problem,
        "fully_specified": fully_specified,
        "streams": {s: {c: clean(v) for c, v in comp.items()} for s, comp in streams.items()},
        "results": {k: clean(v) for k, v in results.items()},
        "open_questions": open_questions,
    }
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, problem + ".json"), "w") as fh:
        json.dump(obj, fh, indent=2)
        fh.write("\n")
    return obj


# ---------------------------------------------------------------- M8
def solve_M8():
    xI = 0.15
    K_eq = 25.0

    def unpack(A0):
        I0 = xI / (1.0 - xI) * A0      # I in S2 = 15 mol% of S2 (S2 = A0 + I0)
        p = 3.0 / I0                   # I only leaves in the purge: p * I0 = 3
        Aout = (A0 - 97.0) / (1.0 - p) # A balance: A0 = 97 + (1 - p) * Aout
        xi = 0.5 * (A0 - Aout)         # 2 A -> B: Aout = A0 - 2 xi
        return p, Aout, xi, I0

    def g(A0):
        p, Aout, xi, I0 = unpack(A0)
        N3 = Aout + xi + I0
        return xi * N3 - K_eq * Aout ** 2   # y_B / y_A^2 = 25

    grid = np.linspace(97.5, 3000.0, 30001)
    vals = np.array([g(a) for a in grid])
    roots = []
    for i in range(len(grid) - 1):
        if np.sign(vals[i]) != np.sign(vals[i + 1]):
            roots.append(brentq(g, grid[i], grid[i + 1], xtol=1e-13))
    phys = []
    for A0 in roots:
        p, Aout, xi, I0 = unpack(A0)
        print("M8 root candidate: A0=%.6f p=%.6f Aout=%.6f xi=%.6f I0=%.6f" % (A0, p, Aout, xi, I0))
        if 0 < p < 1 and Aout > 0 and xi > 0:
            phys.append(A0)
    assert len(phys) == 1, phys
    A0 = phys[0]
    p, Aout, xi, I0 = unpack(A0)
    N3 = Aout + xi + I0
    # balance checks
    assert abs(A0 - (97.0 + (1 - p) * Aout)) < 1e-8
    assert abs(I0 - (3.0 + (1 - p) * I0)) < 1e-8
    assert abs(I0 - 0.15 * (A0 + I0)) < 1e-8

    streams = {
        "S1": {"A": 97.0, "B": 0.0, "I": 3.0},
        "S2": {"A": A0, "B": 0.0, "I": I0},
        "S3": {"A": Aout, "B": xi, "I": I0},
        "S4": {"A": 0.0, "B": xi, "I": 0.0},
        "S5": {"A": Aout, "B": 0.0, "I": I0},
        "S6": {"A": p * Aout, "B": 0.0, "I": p * I0},
        "S7": {"A": (1 - p) * Aout, "B": 0.0, "I": (1 - p) * I0},
    }
    results = {
        "purge_fraction": p,
        "S2_total": A0 + I0,
        "S3_y_B": xi / N3,
        "S4_total": xi,
        "overall_conversion_A": (97.0 - p * Aout) / 97.0,
    }
    print("M8", results)
    return write_json("M8", True, streams, results, [])


# ---------------------------------------------------------------- M9
K9 = np.array([2.5, 0.2, 15.0])  # K for A, B, I


def flash9(z):
    def rr(psi):
        return np.sum(z * (K9 - 1.0) / (1.0 + psi * (K9 - 1.0)))

    psi = brentq(rr, 0.0, 1.0, xtol=1e-14)
    x = z / (1.0 + psi * (K9 - 1.0))
    y = K9 * x
    return psi, x, y


def m9_forward(u):
    A2, B2, I2 = u
    A3 = 0.5 * A2                 # 50% of A in S2 converted to B
    B3 = B2 + 0.5 * A2
    I3 = I2
    F3 = A3 + B3 + I3
    z = np.array([A3, B3, I3]) / F3
    psi, x, y = flash9(z)
    S4 = psi * F3 * y
    S6 = 0.95 * S4
    resid = np.array([
        A2 - (100.0 + S6[0]),
        B2 - S6[1],
        I2 - (2.0 + S6[2]),
    ])
    return resid, dict(A3=A3, B3=B3, I3=I3, F3=F3, psi=psi, x=x, y=y, S4=S4)


def solve_M9():
    best = None
    for guess in ([200.0, 20.0, 20.0], [150.0, 10.0, 10.0], [300.0, 40.0, 30.0], [120.0, 60.0, 5.0]):
        sol, info, ier, msg = fsolve(lambda u: m9_forward(u)[0], guess, full_output=True, xtol=1e-13)
        res = np.max(np.abs(m9_forward(sol)[0]))
        if ier == 1 and res < 1e-8 and sol.min() >= 0:
            best = sol
            break
    assert best is not None
    A2, B2, I2 = best
    resid, d = m9_forward(best)
    psi, x, y, S4, F3 = d["psi"], d["x"], d["y"], d["S4"], d["F3"]
    L = (1.0 - psi) * F3
    S5 = 0.05 * S4
    S6 = 0.95 * S4
    S7 = L * x
    streams = {
        "S1": {"A": 100.0, "B": 0.0, "I": 2.0},
        "S2": {"A": A2, "B": B2, "I": I2},
        "S3": {"A": d["A3"], "B": d["B3"], "I": d["I3"]},
        "S4": {"A": S4[0], "B": S4[1], "I": S4[2]},
        "S5": {"A": S5[0], "B": S5[1], "I": S5[2]},
        "S6": {"A": S6[0], "B": S6[1], "I": S6[2]},
        "S7": {"A": S7[0], "B": S7[1], "I": S7[2]},
    }
    results = {
        "flash_V_over_F": psi,
        "S2_total": A2 + B2 + I2,
        "S6_total": S6.sum(),
        "S7_B": S7[1],
        "S7_A": S7[0],
        "S5_total": S5.sum(),
    }
    print("M9 residual", resid, "psi", psi, results)
    return write_json("M9", True, streams, results, [])


# ---------------------------------------------------------------- M10
def m10_streams(u):
    A2, B2, C2, D2 = u
    S1 = np.array([100.0, 0.0, 0.0, 0.0])
    A3 = 0.5 * A2                     # 50% of A in S2 reacts
    Bpre = B2 + 0.8 * 0.5 * A2        # B in S2 plus B formed (80% of reacted A)
    B3 = 0.95 * Bpre                  # 5% of that B reacts to D
    C3 = C2 + 0.2 * 0.5 * A2          # 20% of reacted A forms C
    D3 = D2 + 0.05 * Bpre
    S3 = np.array([A3, B3, C3, D3])
    S4 = np.array([0.98 * A3, 0.02 * B3, 0.0, 0.0])
    S5 = S3 - S4
    S6 = np.array([S5[0], 0.96 * S5[1], 0.05 * S5[2], 0.0])
    S7 = S5 - S6
    S8 = np.array([0.0, 0.90 * S7[1], 0.80 * S7[2], 0.0])
    S9 = S7 - S8
    S10 = 0.30 * S9
    S11 = 0.70 * S9
    S2_calc = S1 + S4 + S8 + S10     # mixer closure
    return dict(S1=S1, S2=np.array(u, float), S3=S3, S4=S4, S5=S5, S6=S6, S7=S7,
                S8=S8, S9=S9, S10=S10, S11=S11, S2calc=S2_calc)


def solve_M10():
    def resid(u):
        s = m10_streams(u)
        return s["S2"] - s["S2calc"]

    # resid is affine in u: solve exactly from its matrix form
    b = resid(np.zeros(4))
    M = np.column_stack([resid(np.eye(4)[j]) - b for j in range(4)])
    u = np.linalg.solve(M, -b)
    print("M10 max residual", np.max(np.abs(resid(u))))
    s = m10_streams(u)
    names = ["A", "B", "C", "D"]

    def comp(v):
        return {n: float(x) for n, x in zip(names, v)}

    streams = {k: comp(s[k]) for k in ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10", "S11"]}
    results = {
        "S2_total": u.sum(),
        "S4_total": s["S4"].sum(),
        "S8_total": s["S8"].sum(),
        "S10_total": s["S10"].sum(),
        "S6_B": s["S6"][1],
        "S6_xB": s["S6"][1] / s["S6"].sum(),
        "yield_B": s["S6"][1] / 100.0,
    }
    print("M10", results)
    return write_json("M10", True, streams, results, [])


# ---------------------------------------------------------------- M11
COMP11 = ["H2", "CO", "CO2", "CH3OH", "H2O", "CH4"]


def m11_parts(v):
    H2_2, CO_2, CO2_2, c, p = v
    xi1 = 0.30 * CO_2                # CO + 2H2 -> CH3OH
    xi2 = 0.15 * CO2_2               # CO2 + 3H2 -> CH3OH + H2O
    H2_3 = H2_2 - (2 * xi1 + 3 * xi2)
    CO_3 = CO_2 - xi1
    CO2_3 = CO2_2 - xi2
    return dict(xi1=xi1, xi2=xi2, H2_3=H2_3, CO_3=CO_3, CO2_3=CO2_3, c=c, p=p)


def m11_resid(v):
    d = m11_parts(v)
    H2_2, CO_2, CO2_2, c, p = v
    return np.array([
        H2_2 - (700.0 + (1 - p) * d["H2_3"]),
        CO_2 - (200.0 + (1 - p) * d["CO_3"]),
        CO2_2 - (70.0 + (1 - p) * d["CO2_3"]),
        c - (30.0 + (1 - p) * c),
        c - 0.15 * (H2_2 + CO_2 + CO2_2 + c),
    ])


def solve_M11():
    sol = None
    for guess in ([2000.0, 400.0, 150.0, 380.0, 0.08], [1500.0, 300.0, 100.0, 200.0, 0.15],
                  [3000.0, 600.0, 200.0, 500.0, 0.06]):
        s, info, ier, msg = fsolve(m11_resid, guess, full_output=True, xtol=1e-13)
        if ier == 1 and np.max(np.abs(m11_resid(s))) < 1e-7 and 0 < s[4] < 1:
            sol = s
            break
    assert sol is not None
    H2_2, CO_2, CO2_2, c, p = sol
    d = m11_parts(sol)
    print("M11 residual", m11_resid(sol), "sol", sol)
    H2_3, CO_3, CO2_3 = d["H2_3"], d["CO_3"], d["CO2_3"]
    ch3oh, h2o = d["xi1"] + d["xi2"], d["xi2"]
    S5 = {"H2": H2_3, "CO": CO_3, "CO2": CO2_3, "CH3OH": 0.0, "H2O": 0.0, "CH4": c}
    N5 = sum(S5.values())
    S6 = {k: p * v for k, v in S5.items()}
    S7 = {k: (1 - p) * v for k, v in S5.items()}
    streams = {
        "S1": {"H2": 700.0, "CO": 200.0, "CO2": 70.0, "CH3OH": 0.0, "H2O": 0.0, "CH4": 30.0},
        "S2": {"H2": H2_2, "CO": CO_2, "CO2": CO2_2, "CH3OH": 0.0, "H2O": 0.0, "CH4": c},
        "S3": {"H2": H2_3, "CO": CO_3, "CO2": CO2_3, "CH3OH": ch3oh, "H2O": h2o, "CH4": c},
        "S4": {"H2": 0.0, "CO": 0.0, "CO2": 0.0, "CH3OH": ch3oh, "H2O": h2o, "CH4": 0.0},
        "S5": S5,
        "S6": S6,
        "S7": S7,
    }
    results = {
        "purge_fraction": p,
        "S2_total": H2_2 + CO_2 + CO2_2 + c,
        "S6_total": p * N5,
        "S6_H2": p * H2_3,
        "S4_CH3OH": ch3oh,
        "carbon_efficiency": ch3oh / (200.0 + 70.0),
    }
    print("M11", results)
    return write_json("M11", True, streams, results, [])


# ---------------------------------------------------------------- M12
def solve_M12():
    # Specified: purge = 8.0% of S5 (p = 0.08) AND I = 10.0 mol% of S2.
    # Both fix the single purge degree of freedom, so check them against the balances.
    p = 0.08
    I2 = 2.0 / p                         # I balance: p * I2 = 2
    A2 = 98.0 / (1.0 - (1.0 - p) * 0.75) # A balance: A2 = 98 + (1-p) * 0.75 * A2
    S2a = A2 + I2
    S4a = 0.25 * A2
    Ifrac_a = I2 / S2a

    # Alternative: I = 10% of S2 forces p. I2 = 2/p, S2 = 20/p, A2 = S2 - I2 = 18/p.
    # A balance with A2 = 18/p gives p = 4.5 / 84.5.
    p_b = 4.5 / 84.5
    I2b = 2.0 / p_b
    A2b = 18.0 / p_b
    S2b = A2b + I2b
    S4b = 0.25 * A2b
    chk = A2b - (98.0 + (1 - p_b) * 0.75 * A2b)

    print("M12 case A (p=0.08): A2=%.4f I2=%.4f S2=%.4f I frac=%.5f S4=%.4f" % (A2, I2, S2a, Ifrac_a, S4a))
    print("M12 case B (I=10%%): p=%.6f A2=%.4f I2=%.4f S2=%.4f S4=%.4f check=%.2e"
          % (p_b, A2b, I2b, S2b, S4b, chk))

    open_questions = [
        "Over-specified and inconsistent: the problem fixes the purge at 8.0 percent of S5 and also fixes I at "
        "10.0 mol percent of S2. Both fix the one purge degree of freedom, and the balances cannot satisfy both.",
        f"If the 8.0 percent purge is the intended specification: I2 = {I2:.4f} kmol/h, A2 = {A2:.4f} kmol/h, "
        f"S2_total = {S2a:.4f} kmol/h, I = {100 * Ifrac_a:.3f} mol percent of S2 (not 10.0), "
        f"S4_total = {S4a:.4f} kmol/h.",
        f"If the 10.0 mol percent I specification is the intended one: purge_fraction = {p_b:.5f}, "
        f"S2_total = {S2b:.4f} kmol/h, A2 = {A2b:.4f} kmol/h, I2 = {I2b:.4f} kmol/h, S4_total = {S4b:.4f} kmol/h "
        "(not the 8.0 percent purge).",
        "Numbers are left null because the problem does not say which specification holds. Please confirm which "
        "one is intended.",
    ]
    streams = {
        "S1": {"A": 98.0, "B": 0.0, "I": 2.0},
    }
    for name in ["S2", "S3", "S4", "S5", "S6", "S7"]:
        streams[name] = {"A": None, "B": None, "I": None}
    results = {"purge_fraction": None, "S2_total": None, "S4_total": None, "overall_conversion_A": None}
    return write_json("M12", False, streams, results, open_questions)


if __name__ == "__main__":
    solve_M8()
    solve_M9()
    solve_M10()
    solve_M11()
    solve_M12()
    print(sorted(os.listdir(OUT)))
