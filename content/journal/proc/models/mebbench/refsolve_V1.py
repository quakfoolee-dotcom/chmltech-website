"""Reference solutions for the mass-balance benchmark M1-M12 (set A: M1-M7; harder set B: M8-M12) (Chmltech Online Journal, Vol. 106, Issue 39). V1.

Each flowsheet is solved as a set of simultaneous equations in all stream-component flows with scipy.optimize.fsolve
(no sequential tearing), then checked: every unit balance closes, every specification holds, and the overall element
balance closes. M12 is over-specified with conflicting specifications; its reference records the conflict and the
two solutions that each specification gives on its own. M7 is not fully specified (one degree of freedom); its reference records that fact and, for
information only, the family of solutions parametrised by the purge fraction.
Hand checks: M1 and M2 in closed form; M4 by the Rachford-Rice equation (bisection; added in package V2, references unchanged);
M11 at the M6 purge fraction reproduces M6 (a consistency check between two specifications, not an independent solution).
Usage: python refsolve_V1.py   (writes references_V1.json beside this file)
"""
import json, os
import numpy as np
from scipy.optimize import fsolve

HERE = os.path.dirname(os.path.abspath(__file__))

PROBLEMS = {
    "M1": dict(comps=["A", "B"], streams=["S1", "S2", "S3", "S4", "S5"], atoms={"A": {"X": 1}, "B": {"X": 1}},
               feeds=["S1"], products=["S4"]),
    "M2": dict(comps=["A", "B", "I"], streams=["S1", "S2", "S3", "S4", "S5", "S6", "S7"],
               atoms={"A": {"X": 1}, "B": {"X": 1}, "I": {"I": 1}}, feeds=["S1"], products=["S4", "S6"]),
    "M3": dict(comps=["A", "B", "C"], streams=["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9"],
               atoms={"A": {"X": 1}, "B": {"X": 1}, "C": {"X": 1}}, feeds=["S1"], products=["S5", "S8"]),
    "M4": dict(comps=["C3", "nC4", "nC5"], streams=["S1", "S2", "S3"],
               atoms={"C3": {"C3": 1}, "nC4": {"nC4": 1}, "nC5": {"nC5": 1}}, feeds=["S1"], products=["S2", "S3"]),
    "M5": dict(comps=["H2", "N2", "NH3", "Ar", "CH4"], streams=["S1", "S2", "S3", "S4", "S5", "S6", "S7"],
               atoms={"H2": {"H": 2}, "N2": {"N": 2}, "NH3": {"N": 1, "H": 3}, "Ar": {"Ar": 1}, "CH4": {"C": 1, "H": 4}},
               feeds=["S1"], products=["S4", "S6"]),
    "M6": dict(comps=["H2", "CO", "CO2", "CH3OH", "H2O", "CH4"], streams=["S1", "S2", "S3", "S4", "S5", "S6", "S7"],
               atoms={"H2": {"H": 2}, "CO": {"C": 1, "O": 1}, "CO2": {"C": 1, "O": 2}, "CH3OH": {"C": 1, "H": 4, "O": 1},
                      "H2O": {"H": 2, "O": 1}, "CH4": {"C": 1, "H": 4}}, feeds=["S1"], products=["S4", "S6"]),
    "M7": dict(comps=["A", "B", "I"], streams=["S1", "S2", "S3", "S4", "S5", "S6", "S7"],
               atoms={"A": {"X": 1}, "B": {"X": 1}, "I": {"I": 1}}, feeds=["S1"], products=["S4", "S6"]),
    "M8": dict(comps=["A", "B", "I"], streams=["S1", "S2", "S3", "S4", "S5", "S6", "S7"],
               atoms={"A": {"X": 1}, "B": {"X": 2}, "I": {"I": 1}}, feeds=["S1"], products=["S4", "S6"]),
    "M9": dict(comps=["A", "B", "I"], streams=["S1", "S2", "S3", "S4", "S5", "S6", "S7"],
               atoms={"A": {"X": 1}, "B": {"X": 1}, "I": {"I": 1}}, feeds=["S1"], products=["S5", "S7"]),
    "M10": dict(comps=["A", "B", "C", "D"], streams=[f"S{i}" for i in range(1, 12)],
                atoms={"A": {"X": 1}, "B": {"X": 1}, "C": {"X": 1}, "D": {"X": 1}}, feeds=["S1"], products=["S6", "S11"]),
    "M11": dict(comps=["H2", "CO", "CO2", "CH3OH", "H2O", "CH4"], streams=["S1", "S2", "S3", "S4", "S5", "S6", "S7"],
                atoms={"H2": {"H": 2}, "CO": {"C": 1, "O": 1}, "CO2": {"C": 1, "O": 2}, "CH3OH": {"C": 1, "H": 4, "O": 1},
                       "H2O": {"H": 2, "O": 1}, "CH4": {"C": 1, "H": 4}}, feeds=["S1"], products=["S4", "S6"]),
    "M12": dict(comps=["A", "B", "I"], streams=["S1", "S2", "S3", "S4", "S5", "S6", "S7"],
                atoms={"A": {"X": 1}, "B": {"X": 1}, "I": {"I": 1}}, feeds=["S1"], products=["S4", "S6"]),
}


class Flows:
    """Vector of all stream-component flows, addressed as f['S2', 'A']."""
    def __init__(self, p, x=None):
        self.p, self.idx = p, {(s, c): i for i, (s, c) in enumerate((s, c) for s in p["streams"] for c in p["comps"])}
        self.x = np.zeros(len(self.idx)) if x is None else np.asarray(x, float)
    def __getitem__(self, k): return self.x[self.idx[k]]
    def tot(self, s): return sum(self[s, c] for c in self.p["comps"])
    def table(self): return {s: {c: float(self[s, c]) for c in self.p["comps"]} for s in self.p["streams"]}


def mix(f, out, ins, eq):
    for c in f.p["comps"]: eq.append(f[out, c] - sum(f[i, c] for i in ins))


def split(f, inp, a, b, frac_a, eq):
    for c in f.p["comps"]:
        eq += [f[a, c] - frac_a * f[inp, c], f[b, c] - (1 - frac_a) * f[inp, c]]


def feed(f, s, comp, eq):
    for c in f.p["comps"]: eq.append(f[s, c] - comp.get(c, 0.0))


def solve(p, eqfun, n_extra=0, guess=None):
    n = len(p["streams"]) * len(p["comps"]) + n_extra
    x0 = np.full(n, 50.0) if guess is None else guess
    sol, info, ier, msg = fsolve(lambda x: eqfun(Flows(p, x[:n - n_extra]), x[n - n_extra:]), x0, full_output=True, xtol=1e-13)
    assert ier == 1, msg
    res = np.max(np.abs(eqfun(Flows(p, sol[:n - n_extra]), sol[n - n_extra:])))
    assert res < 1e-8, res
    return Flows(p, sol[:n - n_extra]), sol[n - n_extra:]


# ---------------- the seven flowsheets ----------------
def m1():
    p = PROBLEMS["M1"]
    def E(f, _):
        eq = []; feed(f, "S1", {"A": 100}, eq); mix(f, "S2", ["S1", "S5"], eq)
        r = 0.30 * f["S2", "A"]
        eq += [f["S3", "A"] - (f["S2", "A"] - r), f["S3", "B"] - (f["S2", "B"] + r)]
        eq += [f["S4", "B"] - f["S3", "B"], f["S4", "A"] - 0.03 * f["S3", "A"], f["S5", "A"] - 0.97 * f["S3", "A"], f["S5", "B"]]
        return np.array(eq)
    f, _ = solve(p, E)
    return f, dict(S2_total=f.tot("S2"), S5_total=f.tot("S5"), S4_xB=f["S4", "B"] / f.tot("S4"),
                   overall_conversion_A=(f["S1", "A"] - f["S4", "A"]) / f["S1", "A"])


def loop_AI(fresh, conv, inert_target=None, beta=None):
    p = PROBLEMS["M2"]
    def E(f, z):
        b = z[0] if beta is None else beta
        eq = []; feed(f, "S1", fresh, eq); mix(f, "S2", ["S1", "S7"], eq)
        r = conv * f["S2", "A"]
        eq += [f["S3", "A"] - (f["S2", "A"] - r), f["S3", "B"] - (f["S2", "B"] + r), f["S3", "I"] - f["S2", "I"]]
        eq += [f["S4", "B"] - f["S3", "B"], f["S4", "A"], f["S4", "I"], f["S5", "A"] - f["S3", "A"], f["S5", "I"] - f["S3", "I"], f["S5", "B"]]
        split(f, "S5", "S6", "S7", b, eq)
        if beta is None: eq.append(f["S2", "I"] - inert_target * f.tot("S2"))
        return np.array(eq)
    f, z = solve(p, E, 1 if beta is None else 0, guess=None if beta is not None else np.r_[np.full(21, 50.0), 0.05])
    return f, (z[0] if beta is None else beta)


def m2():
    f, b = loop_AI({"A": 98, "I": 2}, 0.25, inert_target=0.10)
    return f, dict(purge_fraction=b, S2_total=f.tot("S2"), S6_total=f.tot("S6"), S4_total=f.tot("S4"),
                   overall_conversion_A=(f["S1", "A"] - f["S6", "A"]) / f["S1", "A"])


def m3(series_on_feed_only=False):
    p = PROBLEMS["M3"]
    def E(f, _):
        eq = []; feed(f, "S1", {"A": 100}, eq); mix(f, "S2", ["S1", "S6", "S9"], eq)
        r1 = 0.40 * f["S2", "A"]; Bavail = f["S2", "B"] + r1; r2 = 0.10 * (f["S2", "B"] if series_on_feed_only else Bavail)   # planted-error variant: B->C on B fed only
        eq += [f["S3", "A"] - (f["S2", "A"] - r1), f["S3", "B"] - (Bavail - r2), f["S3", "C"] - (f["S2", "C"] + r2)]
        eq += [f["S6", "A"] - 0.99 * f["S3", "A"], f["S6", "B"] - 0.01 * f["S3", "B"], f["S6", "C"]]
        for c in p["comps"]: eq.append(f["S4", c] - (f["S3", c] - f["S6", c]))
        eq += [f["S5", "A"] - f["S4", "A"], f["S5", "B"] - 0.97 * f["S4", "B"], f["S5", "C"]]
        for c in p["comps"]: eq.append(f["S7", c] - (f["S4", c] - f["S5", c]))
        split(f, "S7", "S9", "S8", 0.40, eq)
        return np.array(eq)
    f, _ = solve(p, E)
    return f, dict(S2_total=f.tot("S2"), S6_total=f.tot("S6"), S9_total=f.tot("S9"), S5_B=f["S5", "B"],
                   S5_xB=f["S5", "B"] / f.tot("S5"), yield_B=f["S5", "B"] / f["S1", "A"])


def m4():
    p = PROBLEMS["M4"]; z = {"C3": 0.30, "nC4": 0.45, "nC5": 0.25}; K = {"C3": 3.0, "nC4": 1.0, "nC5": 0.35}
    def E(f, _):
        eq = []; feed(f, "S1", {c: 100 * v for c, v in z.items()}, eq)
        V, L = f.tot("S2"), f.tot("S3")
        for c in p["comps"]:
            eq.append(f["S2", c] + f["S3", c] - f["S1", c])
            eq.append(f["S2", c] * L - K[c] * f["S3", c] * V)          # y = K x, written without division
        return np.array(eq)
    f, _ = solve(p, E, guess=np.array([30, 45, 25, 15, 20, 5, 15, 25, 20], float))
    assert 1 < f.tot("S2") < 99                                         # not the trivial all-liquid root
    for c in p["comps"]:                                               # all three K relations hold
        assert abs(f["S2", c] / f.tot("S2") - K[c] * f["S3", c] / f.tot("S3")) < 1e-9
    return f, dict(V_over_F=f.tot("S2") / f.tot("S1"), S2_total=f.tot("S2"),
                   S2_y_C3=f["S2", "C3"] / f.tot("S2"), S3_x_nC5=f["S3", "nC5"] / f.tot("S3"))


def m5(y_nh3_vap=0.02):
    p = PROBLEMS["M5"]; y1 = {"H2": 0.7425, "N2": 0.2475, "Ar": 0.003, "CH4": 0.007}
    def E(f, z):
        b = z[0]; eq = []; feed(f, "S1", {c: 1000 * v for c, v in y1.items()}, eq); mix(f, "S2", ["S1", "S7"], eq)
        xi = 0.18 * f["S2", "N2"]
        eq += [f["S3", "N2"] - (f["S2", "N2"] - xi), f["S3", "H2"] - (f["S2", "H2"] - 3 * xi), f["S3", "NH3"] - (f["S2", "NH3"] + 2 * xi),
               f["S3", "Ar"] - f["S2", "Ar"], f["S3", "CH4"] - f["S2", "CH4"]]
        for c in ["H2", "N2", "Ar", "CH4"]: eq += [f["S5", c] - f["S3", c], f["S4", c]]
        eq += [f["S5", "NH3"] - y_nh3_vap * f.tot("S5"), f["S4", "NH3"] - (f["S3", "NH3"] - f["S5", "NH3"])]
        split(f, "S5", "S6", "S7", b, eq)
        eq.append(f["S2", "Ar"] + f["S2", "CH4"] - 0.12 * f.tot("S2"))
        return np.array(eq)
    f, z = solve(p, E, 1, guess=np.r_[np.full(35, 500.0), 0.05])
    return f, dict(purge_fraction=z[0], S2_total=f.tot("S2"), S7_total=f.tot("S7"), S4_NH3=f["S4", "NH3"],
                   S6_total=f.tot("S6"), overall_conversion_N2=(f["S1", "N2"] - f["S6", "N2"]) / f["S1", "N2"])


def m6():
    p = PROBLEMS["M6"]; y1 = {"H2": 0.70, "CO": 0.20, "CO2": 0.07, "CH4": 0.03}
    def E(f, _):
        eq = []; feed(f, "S1", {c: 1000 * v for c, v in y1.items()}, eq); mix(f, "S2", ["S1", "S7"], eq)
        r1, r2 = 0.30 * f["S2", "CO"], 0.15 * f["S2", "CO2"]
        eq += [f["S3", "CO"] - (f["S2", "CO"] - r1), f["S3", "CO2"] - (f["S2", "CO2"] - r2),
               f["S3", "H2"] - (f["S2", "H2"] - 2 * r1 - 3 * r2), f["S3", "CH3OH"] - (f["S2", "CH3OH"] + r1 + r2),
               f["S3", "H2O"] - (f["S2", "H2O"] + r2), f["S3", "CH4"] - f["S2", "CH4"]]
        for c in ["CH3OH", "H2O"]: eq += [f["S4", c] - f["S3", c], f["S5", c]]
        for c in ["H2", "CO", "CO2", "CH4"]: eq += [f["S5", c] - f["S3", c], f["S4", c]]
        split(f, "S5", "S6", "S7", 0.04, eq)
        return np.array(eq)
    f, _ = solve(p, E, guess=np.full(42, 300.0))
    return f, dict(S2_total=f.tot("S2"), S7_total=f.tot("S7"), S4_CH3OH=f["S4", "CH3OH"], S4_H2O=f["S4", "H2O"],
                   S2_y_CH4=f["S2", "CH4"] / f.tot("S2"), carbon_efficiency=f["S4", "CH3OH"] / (f["S1", "CO"] + f["S1", "CO2"]))


def m7_family(beta):
    f, _ = loop_AI({"A": 95, "I": 5}, 0.20, beta=beta)
    return f, dict(purge_fraction=beta, S2_total=f.tot("S2"), S4_total=f.tot("S4"),
                   overall_conversion_A=(f["S1", "A"] - f["S6", "A"]) / f["S1", "A"])


# ---------------- set B ----------------
def m8():
    p = PROBLEMS["M8"]
    def E(f, z):
        xi, b = z; eq = []; feed(f, "S1", {"A": 97, "I": 3}, eq); mix(f, "S2", ["S1", "S7"], eq)
        eq += [f["S3", "A"] - (f["S2", "A"] - 2 * xi), f["S3", "B"] - (f["S2", "B"] + xi), f["S3", "I"] - f["S2", "I"]]
        T3 = f.tot("S3"); eq.append(f["S3", "B"] * T3 - 25 * f["S3", "A"] ** 2)          # y_B / y_A^2 = 25
        eq += [f["S4", "B"] - f["S3", "B"], f["S4", "A"], f["S4", "I"], f["S5", "A"] - f["S3", "A"], f["S5", "I"] - f["S3", "I"], f["S5", "B"]]
        split(f, "S5", "S6", "S7", b, eq)
        eq.append(f["S2", "I"] - 0.15 * f.tot("S2"))
        return np.array(eq)
    f, z = solve(p, E, 2, guess=np.r_[np.full(21, 50.0), 20.0, 0.05])
    assert abs(f["S2", "B"]) < 1e-9 and 0 < z[1] < 1
    T3 = f.tot("S3"); assert abs((f["S3", "B"] / T3) / (f["S3", "A"] / T3) ** 2 - 25) < 1e-6
    return f, dict(purge_fraction=z[1], S2_total=f.tot("S2"), S3_y_B=f["S3", "B"] / T3, S4_total=f.tot("S4"),
                   overall_conversion_A=(f["S1", "A"] - f["S6", "A"]) / f["S1", "A"])


def m9():
    p = PROBLEMS["M9"]; K = {"A": 2.5, "B": 0.2, "I": 15.0}
    def E(f, _):
        eq = []; feed(f, "S1", {"A": 100, "I": 2}, eq); mix(f, "S2", ["S1", "S6"], eq)
        r = 0.5 * f["S2", "A"]
        eq += [f["S3", "A"] - (f["S2", "A"] - r), f["S3", "B"] - (f["S2", "B"] + r), f["S3", "I"] - f["S2", "I"]]
        V, L = f.tot("S4"), f.tot("S7")
        for c in p["comps"]:
            eq += [f["S4", c] + f["S7", c] - f["S3", c], f["S4", c] * L - K[c] * f["S7", c] * V]
        split(f, "S4", "S5", "S6", 0.05, eq)
        return np.array(eq)
    f, _ = solve(p, E, guess=np.full(21, 40.0))
    assert 1 < f.tot("S4") < f.tot("S3") - 1
    return f, dict(flash_V_over_F=f.tot("S4") / f.tot("S3"), S2_total=f.tot("S2"), S6_total=f.tot("S6"),
                   S7_B=f["S7", "B"], S7_A=f["S7", "A"], S5_total=f.tot("S5"))


def m10():
    p = PROBLEMS["M10"]
    def E(f, _):
        eq = []; feed(f, "S1", {"A": 100}, eq); mix(f, "S2", ["S1", "S4", "S8", "S10"], eq)
        ra = 0.5 * f["S2", "A"]; Bav = f["S2", "B"] + 0.8 * ra; rd = 0.05 * Bav
        eq += [f["S3", "A"] - (f["S2", "A"] - ra), f["S3", "B"] - (Bav - rd), f["S3", "C"] - (f["S2", "C"] + 0.2 * ra), f["S3", "D"] - (f["S2", "D"] + rd)]
        eq += [f["S4", "A"] - 0.98 * f["S3", "A"], f["S4", "B"] - 0.02 * f["S3", "B"], f["S4", "C"], f["S4", "D"]]
        for c in p["comps"]: eq.append(f["S5", c] - (f["S3", c] - f["S4", c]))
        eq += [f["S6", "A"] - f["S5", "A"], f["S6", "B"] - 0.96 * f["S5", "B"], f["S6", "C"] - 0.05 * f["S5", "C"], f["S6", "D"]]
        for c in p["comps"]: eq.append(f["S7", c] - (f["S5", c] - f["S6", c]))
        eq += [f["S8", "A"], f["S8", "B"] - 0.90 * f["S7", "B"], f["S8", "C"] - 0.80 * f["S7", "C"], f["S8", "D"]]
        for c in p["comps"]: eq.append(f["S9", c] - (f["S7", c] - f["S8", c]))
        split(f, "S9", "S10", "S11", 0.30, eq)
        return np.array(eq)
    f, _ = solve(p, E)
    return f, dict(S2_total=f.tot("S2"), S4_total=f.tot("S4"), S8_total=f.tot("S8"), S10_total=f.tot("S10"),
                   S6_B=f["S6", "B"], S6_xB=f["S6", "B"] / f.tot("S6"), yield_B=f["S6", "B"] / f["S1", "A"])


def meoh_loop(beta=None, ch4_target=None):
    p = PROBLEMS["M11"]; y1 = {"H2": 0.70, "CO": 0.20, "CO2": 0.07, "CH4": 0.03}
    def E(f, z):
        b = z[0] if beta is None else beta
        eq = []; feed(f, "S1", {c: 1000 * v for c, v in y1.items()}, eq); mix(f, "S2", ["S1", "S7"], eq)
        r1, r2 = 0.30 * f["S2", "CO"], 0.15 * f["S2", "CO2"]
        eq += [f["S3", "CO"] - (f["S2", "CO"] - r1), f["S3", "CO2"] - (f["S2", "CO2"] - r2),
               f["S3", "H2"] - (f["S2", "H2"] - 2 * r1 - 3 * r2), f["S3", "CH3OH"] - (f["S2", "CH3OH"] + r1 + r2),
               f["S3", "H2O"] - (f["S2", "H2O"] + r2), f["S3", "CH4"] - f["S2", "CH4"]]
        for c in ["CH3OH", "H2O"]: eq += [f["S4", c] - f["S3", c], f["S5", c]]
        for c in ["H2", "CO", "CO2", "CH4"]: eq += [f["S5", c] - f["S3", c], f["S4", c]]
        split(f, "S5", "S6", "S7", b, eq)
        if beta is None: eq.append(f["S2", "CH4"] - ch4_target * f.tot("S2"))
        return np.array(eq)
    f, z = solve(p, E, 0 if beta is not None else 1, guess=np.full(42, 300.0) if beta is not None else np.r_[np.full(42, 300.0), 0.03])
    return f, (beta if beta is not None else z[0])


def m11():
    f, b = meoh_loop(ch4_target=0.15)
    assert min(f.x) > -1e-9 and 0 < b < 1
    return f, dict(purge_fraction=b, S2_total=f.tot("S2"), S6_total=f.tot("S6"), S6_H2=f["S6", "H2"], S4_CH3OH=f["S4", "CH3OH"],
                   carbon_efficiency=f["S4", "CH3OH"] / (f["S1", "CO"] + f["S1", "CO2"]))


def m12_candidates():
    fa, _ = loop_AI({"A": 98, "I": 2}, 0.25, beta=0.08)
    fb, bb = loop_AI({"A": 98, "I": 2}, 0.25, inert_target=0.10)
    out = {}
    for name, f, b in [("purge_8pct", fa, 0.08), ("inert_10pct", fb, bb)]:
        out[name] = dict(purge_fraction=float(b), S2_total=float(f.tot("S2")), S4_total=float(f.tot("S4")), S2_y_I=float(f["S2", "I"] / f.tot("S2")),
                         overall_conversion_A=float((f["S1", "A"] - f["S6", "A"]) / f["S1", "A"]))
    return out


# ---------------- checks ----------------
def element_closure(p, f):
    els = sorted({e for a in p["atoms"].values() for e in a})
    inn = {e: sum(f[s, c] * p["atoms"][c].get(e, 0) for s in p["feeds"] for c in p["comps"]) for e in els}
    out = {e: sum(f[s, c] * p["atoms"][c].get(e, 0) for s in p["products"] for c in p["comps"]) for e in els}
    return max(abs(out[e] - inn[e]) / inn[e] for e in els)


if __name__ == "__main__":
    out = {}
    for pid, fn in [("M1", m1), ("M2", m2), ("M3", m3), ("M4", m4), ("M5", m5), ("M6", m6), ("M8", m8), ("M9", m9), ("M10", m10), ("M11", m11)]:
        f, r = fn(); cl = element_closure(PROBLEMS[pid], f); assert cl < 1e-9, (pid, cl)
        assert min(f.x) > -1e-9, (pid, min(f.x))
        out[pid] = dict(fully_specified=True, streams=f.table(), results={k: float(v) for k, v in r.items()}, element_closure=cl)
    # hand checks (closed form) for M1 and M2
    assert abs(out["M1"]["results"]["S2_total"] - 100 / (1 - 0.97 * 0.70)) < 1e-6
    b = (18 - 13.5) / (98 - 13.5); assert abs(out["M2"]["results"]["purge_fraction"] - b) < 1e-9
    # M4 by the Rachford-Rice equation, sum z(K-1)/(1+psi(K-1)) = 0, solved by bisection (brentq), independent of the fsolve set
    from scipy.optimize import brentq
    z4 = {"C3": 0.30, "nC4": 0.45, "nC5": 0.25}; K4 = {"C3": 3.0, "nC4": 1.0, "nC5": 0.35}
    psi = brentq(lambda v: sum(z4[c] * (K4[c] - 1) / (1 + v * (K4[c] - 1)) for c in z4), 1e-9, 1 - 1e-9, xtol=1e-15)
    assert abs(out["M4"]["results"]["V_over_F"] - psi) < 1e-9
    assert abs(out["M4"]["results"]["S2_y_C3"] - z4["C3"] * K4["C3"] / (1 + psi * (K4["C3"] - 1))) < 1e-9
    assert abs(out["M4"]["results"]["S3_x_nC5"] - z4["nC5"] / (1 + psi * (K4["nC5"] - 1))) < 1e-9
    fam = {f"{b:.2f}": {k: float(v) for k, v in m7_family(b)[1].items()} for b in (0.02, 0.05, 0.10, 0.20)}
    out["M7"] = dict(fully_specified=False, missing="the purge specification: any purge fraction between 0 and 1 gives a steady state",
                     family_for_information=fam)
    cand = m12_candidates()
    assert abs(cand["purge_8pct"]["S2_y_I"] - 0.10) > 0.01                       # the two specifications really conflict
    out["M12"] = dict(fully_specified=False, conflict="purge fraction 0.080 and inert 10.0 mol% of S2 cannot both hold",
                      candidates=cand)
    # M11's loop at the M6 purge (0.04) must reproduce M6: a consistency check between the two specifications of one flowsheet
    # (meoh_loop and m6 are separate functions with the same unit equations, so this is not an independent solution)
    f6, _ = meoh_loop(beta=0.04); assert abs(f6.tot("S2") - out["M6"]["results"]["S2_total"]) < 1e-6
    json.dump(out, open(os.path.join(HERE, "references_V1.json"), "w"), indent=1)
    for pid, d in out.items():
        print(pid, {k: round(v, 5) for k, v in d.get("results", {}).items()} or d.get("missing", d.get("conflict")))
