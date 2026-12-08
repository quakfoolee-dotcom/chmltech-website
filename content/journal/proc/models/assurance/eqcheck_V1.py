"""Equilibrium check (added in Draft V2): converter outlet against NH3 synthesis equilibrium, Gillespie-Beattie Ka and Kphi. Run: python3 -I eqcheck_V1.py ."""
import sys, copy, math
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else ".")
import refpackage_V1 as rp
def logKa(T): return -2.691122*math.log10(T) - 5.519265e-5*T + 1.848863e-7*T**2 + 2001.6/T + 2.6899
def logKphi(T, Patm): return (0.1191849/T + 91.87212/T**2 + 25122730/T**4)*Patm
def ratio(y, T, Pbar, phi=True):
    Patm = Pbar/1.01325
    Ky = y['NH3']/(y['N2']**0.5*y['H2']**1.5)
    Q = Ky/Patm*(10**(-logKphi(T, Patm)) if phi else 1)
    return Q/10**logKa(T)
for Ts in (-10.0, 30.0):
    b = copy.deepcopy(rp.BASIS); b['T_sep_C'] = Ts
    S = rp.package(b)['hmb']['streams']; s = S['S5']
    n = {c: s['vap'][c]+s['liq'][c] for c in rp.COMP}; t = sum(n.values()); y = {c: n[c]/t for c in n}
    T = s['T_C']+273.15
    # equilibrium temperature for this composition: Q/Ka = 1
    lo, hi = 600.0, 1100.0
    for _ in range(100):
        m = (lo+hi)/2
        if ratio(y, m, s["P_bar"]) < 1: lo = m
        else: hi = m
    print(f"Tsep {Ts}: T5 {s['T_C']:.1f} C, Q/Ka with Kphi {ratio(y,T,s['P_bar']):.3f}, ideal {ratio(y,T,s['P_bar'],False):.3f}, Teq {m-273.15:.1f} C, approach {m-T:.1f} K")
