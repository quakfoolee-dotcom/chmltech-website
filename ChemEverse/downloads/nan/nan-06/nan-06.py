# NAN06 · Hydrothermal and solvothermal synthesis
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(T, C0, h, t):
    if not 360 <= T <= 500:
        raise ValueError('Synthetic state temperature (K) must be in [360, 500]')
    if not 4 <= C0 <= 30:
        raise ValueError('Initial formula-unit concentration (mM) must be in [4, 30]')
    if not 8 <= h <= 30:
        raise ValueError('Apparent dissolution enthalpy (kJ/mol) must be in [8, 30]')
    if not 0 <= t <= 90:
        raise ValueError('Model elapsed time (min) must be in [0, 90]')
    ceq = 5*exp(h*1000/8.314*(1/420-1/T))  # Conditional solubility (mM)
    S = C0/ceq  # Saturation ratio (1)
    potential = max(0,C0-ceq)  # Equilibrium production potential (mM)
    p = potential*(1-exp(-0.05*t))  # Finite-time solid-equivalent inventory (mM)
    diss = C0-p  # Remaining dissolved concentration (mM)
    yieldpct = 100*p/C0  # Model recovery (%)
    return {
        'Conditional solubility (mM)': ceq,
        'Saturation ratio (1)': S,
        'Equilibrium production potential (mM)': potential,
        'Finite-time solid-equivalent inventory (mM)': p,
        'Remaining dissolved concentration (mM)': diss,
        'Model recovery (%)': yieldpct,
    }

def model(T, C0, h, t):
    # Ordered outputs for numerical sweeps
    return tuple(solve(T, C0, h, t).values())

# T: Synthetic state temperature (K) [360, 500]
# C0: Initial formula-unit concentration (mM) [4, 30]
# h: Apparent dissolution enthalpy (kJ/mol) [8, 30]
# t: Model elapsed time (min) [0, 90]
CASE_A = [420, 18, 18, 30]
CASE_B = [460, 18, 18, 30]
CASE_C = [460, 18, 18, 60]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
