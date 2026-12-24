"""Hand correlations for gas holdup in an air-water bubble column, and the measured data (Gemello et al. 2018, Table 2)."""
import math
G, RL, ML, SIG, RG, MG = 9.81, 998.2, 1.0e-3, 0.0728, 1.2, 1.82e-5
EXP = {.03: .128, .06: .200, .09: .208, .16: .263, .25: .322, .35: .373}
def hughmark(U): return 1 / (2 + .35 / U * (RL / 1000 * SIG * 1000 / 72) ** (1 / 3))
def akita(U, D=.4):
    k = .20 * (G * D * D * RL / SIG) ** .125 * (G * D ** 3 / (ML / RL) ** 2) ** (1 / 12) * U / math.sqrt(G * D); lo, hi = 0., .8
    for _ in range(80):
        m = (lo + hi) / 2; lo, hi = (m, hi) if m / (1 - m) ** 4 < k else (lo, m)
    return lo
def hikita(U): return .672 * (U * ML / SIG) ** .578 * (ML ** 4 * G / (RL * SIG ** 3)) ** -.131 * (RG / RL) ** .062 * (MG / ML) ** .107
def reilly(U): return 296 * U ** .44 * RL ** -.98 * SIG ** -.16 * RG ** .19 + .009
def tomiyama_vt(d):                       # terminal velocity of one bubble, the drag law used in the CFD (A = 24)
    Eo = G * (RL - RG) * d * d / SIG; v = .2
    for _ in range(200):
        Re = RL * v * d / ML; Cd = max(min(24 / Re * (1 + .15 * Re ** .687), 72 / Re), 8 / 3 * Eo / (Eo + 4)); v = .5 * v + .5 * math.sqrt(4 / 3 * G * d * (RL - RG) / RL / Cd)
    return v
def driftless(U, d=6.5e-3, n=0):          # no circulation: gas slips through still liquid, buoyancy = drag x (1-a)^n
    vt = tomiyama_vt(d); lo, hi = 0., .95; g = lambda a: U / a - vt * (1 - a) ** (-n / 2) * (1 - a) ** .5 if a > 0 else 1e9
    for _ in range(80):
        m = (lo + hi) / 2
        if g(m) > 0: lo = m
        else: hi = m
    return lo
CORR = {"Hughmark (1967)": hughmark, "Akita and Yoshida (1973)": akita, "Hikita et al. (1980)": hikita, "Reilly et al. (1986)": reilly}
if __name__ == "__main__":
    print("vt", [round(tomiyama_vt(d), 3) for d in (5e-3, 6.5e-3, 8e-3)])
    for U, e in EXP.items(): print(U, "exp", e, {k[:6]: round(f(U), 3) for k, f in CORR.items()}, {k[:6]: round(f(U) / e - 1, 2) for k, f in CORR.items()})
