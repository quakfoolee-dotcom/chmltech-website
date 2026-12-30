# NAN05 · Sol–gel processing and network formation
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(f, k, t):
    if not 2.2 <= f <= 6:
        raise ValueError('Effective functionality (1) must be in [2.2, 6]')
    if not 0.01 <= k <= 0.2:
        raise ValueError('Conversion constant (min⁻¹) must be in [0.01, 0.2]')
    if not 0 <= t <= 120:
        raise ValueError('Elapsed time (min) must be in [0, 120]')
    p = 100*(1-exp(-k*t))  # Site conversion (%)
    pc = 100/(f-1)  # Ideal critical conversion (%)
    b = (f-1)*p/100  # Branching factor (1)
    tc = -log(1-pc/100)/k  # Ideal gel threshold time (min)
    margin = b-1  # Connectivity margin (1)
    return {
        'Site conversion (%)': p,
        'Ideal critical conversion (%)': pc,
        'Branching factor (1)': b,
        'Ideal gel threshold time (min)': tc,
        'Connectivity margin (1)': margin,
    }

def model(f, k, t):
    # Ordered outputs for numerical sweeps
    return tuple(solve(f, k, t).values())

# f: Effective functionality (1) [2.2, 6]
# k: Conversion constant (min⁻¹) [0.01, 0.2]
# t: Elapsed time (min) [0, 120]
CASE_A = [3.5, 0.05, 18]
CASE_B = [2.5, 0.05, 18]
CASE_C = [2.5, 0.15, 18]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
