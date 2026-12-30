# NAN07 · Controlled precipitation and micromixing
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(A, B, K, tmix):
    if not 0.5 <= A <= 15:
        raise ValueError('Initial mixed ion A concentration (mM) must be in [0.5, 15]')
    if not 0.5 <= B <= 15:
        raise ValueError('Initial mixed ion B concentration (mM) must be in [0.5, 15]')
    if not 0.1 <= K <= 10:
        raise ValueError('Conditional product ((mM)²) must be in [0.1, 10]')
    if not 5 <= tmix <= 200:
        raise ValueError('Synthetic mixing time (ms) must be in [5, 200]')
    Q = A*B  # Initial concentration product ((mM)²)
    S = Q/K  # Concentration quotient ratio (1)
    p = max(0,(A+B-sqrt((A-B)**2+4*K))/2)  # Solid formula-unit concentration (mM)
    ra = A-p  # Residual A (mM)
    rb = B-p  # Residual B (mM)
    conv = 100*p/A  # A recovery (%)
    ratio = tmix/50  # Mixing-to-induction time (1)
    return {
        'Initial concentration product ((mM)²)': Q,
        'Concentration quotient ratio (1)': S,
        'Solid formula-unit concentration (mM)': p,
        'Residual A (mM)': ra,
        'Residual B (mM)': rb,
        'A recovery (%)': conv,
        'Mixing-to-induction time (1)': ratio,
    }

def model(A, B, K, tmix):
    # Ordered outputs for numerical sweeps
    return tuple(solve(A, B, K, tmix).values())

# A: Initial mixed ion A concentration (mM) [0.5, 15]
# B: Initial mixed ion B concentration (mM) [0.5, 15]
# K: Conditional product ((mM)²) [0.1, 10]
# tmix: Synthetic mixing time (ms) [5, 200]
CASE_A = [8, 8, 1, 25]
CASE_B = [8, 12, 1, 25]
CASE_C = [8, 12, 1, 150]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
