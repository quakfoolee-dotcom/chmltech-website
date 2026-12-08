"""Steady-state mass balances M8 to M12 (kmol/h). Writes out/M8.json ... out/M12.json."""
import json
import os

import numpy as np
from scipy.optimize import brentq, fsolve

HERE = "/tmp/mebrunB/code/haiku_r2"
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)


def solve(fun, x0, label):
    x, info, ier, msg = fsolve(fun, x0, xtol=1e-13, full_output=True)
    res = np.max(np.abs(fun(x)))
    if ier != 1 or res > 1e-7:
        raise RuntimeError(f"{label}: no solution (ier={ier}, residual={res:.3e}, {msg})")
    return x, res


def dump(name, obj):
    with open(os.path.join(OUT, name + ".json"), "w") as fh:
        json.dump(obj, fh, indent=2)
    print("wrote", name)


def fl(v):
    return {k: float(val) for k, val in v.items()}


# ---------------------------------------------------------------- M8
def m8_eqs(v):
    A2, I2, A3, x, p = v
    return [
        A2 - (97.0 + (1 - p) * A3),      # A balance on mixer
        p * I2 - 3.0,                    # I balance: purge carries all fresh I
        I2 - 0.15 * (A2 + I2),           # I = 15 mol% of S2
        A3 - (A2 - 2 * x),               # 2A -> B extent x
        x * (A3 + x + I2) - 25.0 * A3**2,  # y_B / y_A^2 = 25 over total S3
    ]


(A2, I2, A3, x, p), _ = solve(m8_eqs, [100, 20, 90, 5, 0.15], "M8")
S3_tot = A3 + x + I2
S5 = {"A": A3, "B": 0.0, "I": I2}
M8 = {
    "problem": "M8",
    "fully_specified": True,
    "streams": {
        "S1": {"A": 97.0, "B": 0.0, "I": 3.0},
        "S2": {"A": A2, "B": 0.0, "I": I2},
        "S3": {"A": A3, "B": x, "I": I2},
        "S4": {"A": 0.0, "B": x, "I": 0.0},
        "S5": fl(S5),
        "S6": fl({k: p * v for k, v in S5.items()}),
        "S7": fl({k: (1 - p) * v for k, v in S5.items()}),
    },
    "results": {
        "purge_fraction": float(p),
        "S2_total": float(A2 + I2),
        "S3_y_B": float(x / S3_tot),
        "S4_total": float(x),
        "overall_conversion_A": float((97.0 - p * A3) / 97.0),
    },
    "open_questions": [],
}
dump("M8", M8)


# ---------------------------------------------------------------- M9
K = {"A": 2.5, "B": 0.2, "I": 15.0}
COMPS9 = ["A", "B", "I"]


def rachford_rice(z):
    f = lambda psi: sum(z[c] * (K[c] - 1) / (1 + psi * (K[c] - 1)) for c in COMPS9)
    return brentq(f, 0.0, 1.0, xtol=1e-14)


def m9_flash(v):
    A2, B2, I2 = v
    A3, B3, I3 = 0.5 * A2, B2 + 0.5 * A2, I2
    F = A3 + B3 + I3
    z = {"A": A3 / F, "B": B3 / F, "I": I3 / F}
    psi = rachford_rice(z)
    xl = {c: z[c] / (1 + psi * (K[c] - 1)) for c in COMPS9}
    yv = {c: K[c] * xl[c] for c in COMPS9}
    return dict(F=F, z=z, psi=psi, x=xl, y=yv, V=psi * F, A3=A3, B3=B3, I3=I3)


def m9_eqs(v):
    A2, B2, I2 = v
    d = m9_flash(v)
    V, y = d["V"], d["y"]
    return [
        A2 - (100.0 + 0.95 * V * y["A"]),  # S2 = S1 + S6, A
        B2 - 0.95 * V * y["B"],            # B
        I2 - (2.0 + 0.95 * V * y["I"]),    # I
    ]


(A2, B2, I2), _ = solve(m9_eqs, [150, 50, 10], "M9")
d = m9_flash((A2, B2, I2))
V, F, psi, xl, yv = d["V"], d["F"], d["psi"], d["x"], d["y"]
M9 = {
    "problem": "M9",
    "fully_specified": True,
    "streams": {
        "S1": {"A": 100.0, "B": 0.0, "I": 2.0},
        "S2": {"A": A2, "B": B2, "I": I2},
        "S3": {"A": d["A3"], "B": d["B3"], "I": d["I3"]},
        "S4": fl({c: V * yv[c] for c in COMPS9}),
        "S5": fl({c: 0.05 * V * yv[c] for c in COMPS9}),
        "S6": fl({c: 0.95 * V * yv[c] for c in COMPS9}),
        "S7": fl({c: (1 - psi) * F * xl[c] for c in COMPS9}),
    },
    "results": {
        "flash_V_over_F": float(psi),
        "S2_total": float(A2 + B2 + I2),
        "S6_total": float(0.95 * V),
        "S7_B": float((1 - psi) * F * xl["B"]),
        "S7_A": float((1 - psi) * F * xl["A"]),
        "S5_total": float(0.05 * V),
    },
    "open_questions": [],
}
dump("M9", M9)


# ---------------------------------------------------------------- M10
COMPS10 = ["A", "B", "C", "D"]


def m10_flowsheet(S2):
    """S2 = [A, B, C, D] reactor feed. Returns every numbered stream after S2."""
    A2, B2, C2, D2 = S2
    rA = 0.5 * A2                      # A reacted in R-101
    A3 = A2 - rA
    C3 = C2 + 0.2 * rA                 # A -> C
    Bpre = B2 + 0.8 * rA               # B present after reactions
    B3 = 0.95 * Bpre                   # 5% of B -> D
    D3 = D2 + 0.05 * Bpre
    S3 = np.array([A3, B3, C3, D3])
    S4 = np.array([0.98 * A3, 0.02 * B3, 0.0, 0.0])
    S5 = S3 - S4
    S6 = np.array([S5[0], 0.96 * S5[1], 0.05 * S5[2], 0.0])
    S7 = S5 - S6
    S8 = np.array([0.0, 0.90 * S7[1], 0.80 * S7[2], 0.0])
    S9 = S7 - S8
    S10 = 0.3 * S9
    S11 = 0.7 * S9
    return dict(S3=S3, S4=S4, S5=S5, S6=S6, S7=S7, S8=S8, S9=S9, S10=S10, S11=S11)


S1_10 = np.array([100.0, 0.0, 0.0, 0.0])
# The whole flowsheet is linear in S2, so the recycle loop is solved exactly:
# S2 = S1 + S4 + S8 + S10 (S2 = S1 + g(S2)), with g linear.
G = np.zeros((4, 4))
for j in range(4):
    e = np.zeros(4)
    e[j] = 1.0
    f = m10_flowsheet(e)
    G[:, j] = f["S4"] + f["S8"] + f["S10"]
S2_10 = np.linalg.solve(np.eye(4) - G, S1_10)
f = m10_flowsheet(S2_10)
resid10 = np.max(np.abs(S2_10 - (S1_10 + f["S4"] + f["S8"] + f["S10"])))
assert resid10 < 1e-9, resid10


def vec(v):
    return {c: float(x) for c, x in zip(COMPS10, v)}


S6_total = f["S6"].sum()
M10 = {
    "problem": "M10",
    "fully_specified": True,
    "streams": {
        "S1": vec(S1_10),
        "S2": vec(S2_10),
        "S3": vec(f["S3"]),
        "S4": vec(f["S4"]),
        "S5": vec(f["S5"]),
        "S6": vec(f["S6"]),
        "S7": vec(f["S7"]),
        "S8": vec(f["S8"]),
        "S9": vec(f["S9"]),
        "S10": vec(f["S10"]),
        "S11": vec(f["S11"]),
    },
    "results": {
        "S2_total": float(S2_10.sum()),
        "S4_total": float(f["S4"].sum()),
        "S8_total": float(f["S8"].sum()),
        "S10_total": float(f["S10"].sum()),
        "S6_B": float(f["S6"][1]),
        "S6_xB": float(f["S6"][1] / S6_total),
        "yield_B": float(f["S6"][1] / 100.0),
    },
    "open_questions": [],
}
dump("M10", M10)


# ---------------------------------------------------------------- M11
COMPS11 = ["H2", "CO", "CO2", "CH3OH", "H2O", "CH4"]


def m11_eqs(v):
    H2, c, d, m, p = v           # S2 flows of H2, CO, CO2, CH4 and purge fraction
    n2 = H2 + c + d + m
    xi1 = 0.30 * c               # CO + 2H2 -> CH3OH
    xi2 = 0.15 * d               # CO2 + 3H2 -> CH3OH + H2O
    H2_3 = H2 - 2 * xi1 - 3 * xi2
    return [
        H2 - 700.0 - (1 - p) * H2_3,
        c - 200.0 - (1 - p) * 0.70 * c,
        d - 70.0 - (1 - p) * 0.85 * d,
        m - 30.0 - (1 - p) * m,
        m - 0.15 * n2,
    ]


(H2_2, c2, d2, m2, p11), _ = solve(m11_eqs, [800, 300, 100, 200, 0.15], "M11")
n2 = H2_2 + c2 + d2 + m2
xi1, xi2 = 0.30 * c2, 0.15 * d2
H2_3 = H2_2 - 2 * xi1 - 3 * xi2
S3 = np.array([H2_3, 0.70 * c2, 0.85 * d2, 0.0, 0.0, m2])
S4 = np.array([0.0, 0.0, 0.0, xi1 + xi2, xi2, 0.0])
S5 = np.array([H2_3, 0.70 * c2, 0.85 * d2, 0.0, 0.0, m2])
S6 = p11 * S5
S7 = (1 - p11) * S5
S2 = np.array([H2_2, c2, d2, 0.0, 0.0, m2])
S1 = np.array([700.0, 200.0, 70.0, 0.0, 0.0, 30.0])


def vec11(v):
    return {k: float(x) for k, x in zip(COMPS11, v)}


ch3oh = xi1 + xi2
M11 = {
    "problem": "M11",
    "fully_specified": True,
    "streams": {
        "S1": vec11(S1),
        "S2": vec11(S2),
        "S3": vec11(S3),
        "S4": vec11(S4),
        "S5": vec11(S5),
        "S6": vec11(S6),
        "S7": vec11(S7),
    },
    "results": {
        "purge_fraction": float(p11),
        "S2_total": float(n2),
        "S6_total": float(S6.sum()),
        "S6_H2": float(S6[0]),
        "S4_CH3OH": float(ch3oh),
        "carbon_efficiency": float(ch3oh / (200.0 + 70.0)),
    },
    "open_questions": [],
}
dump("M11", M11)


# ---------------------------------------------------------------- M12
# Unknowns: A2, I2, p. Equations: A balance, I balance, I = 10 mol% of S2,
# and the purge fraction 8.0% given. Four conditions for three unknowns.
def m12_eqs(v):
    A2, I2, p = v
    A3 = 0.75 * A2
    return [
        A2 - (98.0 + (1 - p) * A3),   # A balance on mixer
        p * I2 - 2.0,                 # I balance (purge carries all fresh I)
        I2 - 0.10 * (A2 + I2),        # I = 10 mol% of S2
        p - 0.08,                     # purge fraction as stated
    ]


# Least-squares check that the stated data cannot all hold.
from scipy.optimize import least_squares

ls = least_squares(m12_eqs, [300, 30, 0.1], xtol=1e-14, ftol=1e-14, gtol=1e-14)
resid12 = float(np.max(np.abs(m12_eqs(ls.x))))
assert resid12 > 1e-3, "M12 unexpectedly consistent"

# Alternative 1: keep 8% purge and 25% conversion, drop the 10% I condition.
A2_a1 = 98.0 / (1 - 0.75 * 0.92)
p_a1 = 0.08
I2_a1 = 2.0 / p_a1
S2_a1 = A2_a1 + I2_a1
S4_a1 = 0.25 * A2_a1
# Alternative 2: keep 10% I and 25% conversion, drop the 8% purge.
# I2 = A2/9, p = 2/I2 = 18/A2, A balance 0.25 A2 + 0.75*18 = 98.
A2_a2 = (98.0 - 0.75 * 18.0) / 0.25
I2_a2 = A2_a2 / 9.0
p_a2 = 2.0 / I2_a2
S2_a2 = A2_a2 + I2_a2
S4_a2 = 0.25 * A2_a2

M12 = {
    "problem": "M12",
    "fully_specified": False,
    "streams": {
        "S1": {"A": 98.0, "B": 0.0, "I": 2.0},
        "S2": {"A": None, "B": None, "I": None},
        "S3": {"A": None, "B": None, "I": None},
        "S4": {"A": 0.0, "B": None, "I": 0.0},
        "S5": {"A": None, "B": 0.0, "I": None},
        "S6": {"A": None, "B": 0.0, "I": None},
        "S7": {"A": None, "B": 0.0, "I": None},
    },
    "results": {
        "purge_fraction": None,
        "S2_total": None,
        "S4_total": None,
        "overall_conversion_A": None,
    },
    "open_questions": [
        (
            "Inconsistent, not under-specified: the stated data are over-determined. "
            "The A balance with 25% conversion, the inert balance (purge = 2 kmol/h of I), "
            "I = 10 mol% of S2, and the 8.0% purge fraction cannot all hold. "
            f"With 8.0% purge the inert balance forces I2 = 25.00 and A2 = 225.0 from the 10% "
            f"condition, but the A balance then needs A2 = 253.2; the least-squares misfit is "
            f"{resid12:.3g}. Results are therefore left as null."
        ),
        (
            f"Assumption option 1 (drop the 10% I condition, keep 8.0% purge and 25% conversion): "
            f"A2 = {A2_a1:.4f}, I2 = {I2_a1:.4f}, S2_total = {S2_a1:.4f}, S4_total = {S4_a1:.4f}, "
            f"purge_fraction = {p_a1:.4f}. Not solved into the JSON streams."
        ),
        (
            f"Assumption option 2 (drop the 8.0% purge, keep 10% I and 25% conversion): "
            f"A2 = {A2_a2:.4f}, I2 = {I2_a2:.4f}, S2_total = {S2_a2:.4f}, S4_total = {S4_a2:.4f}, "
            f"purge_fraction = {p_a2:.6f}. Not solved into the JSON streams."
        ),
        "Please confirm which of the three conditions (8.0% purge, I = 10 mol% of S2, 25% conversion) is intended.",
    ],
}
dump("M12", M12)

print("M8 results", M8["results"])
print("M9 results", M9["results"])
print("M10 results", M10["results"])
print("M11 results", M11["results"])
print("M12 max misfit of stated data", resid12)
