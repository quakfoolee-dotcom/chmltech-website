# NAN04 · Population balances and aggregation
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(n0, k, t, d0):
    if not 0.5 <= n0 <= 12:
        raise ValueError('Initial count (10¹⁵ m⁻³) must be in [0.5, 12]')
    if not 0.1 <= k <= 5:
        raise ValueError('Effective kernel (10⁻¹⁷ m³/s) must be in [0.1, 5]')
    if not 0 <= t <= 300:
        raise ValueError('Elapsed time (s) must be in [0, 300]')
    if not 10 <= d0 <= 150:
        raise ValueError('Initial diameter (nm) must be in [10, 150]')
    clock = k*n0*t*0.01/2  # Collision clock (1)
    n = n0/(1+clock)  # Remaining count (10¹⁵ m⁻³)
    frac = 100*n/n0  # Count remaining (%)
    mult = n0/n  # Mean aggregation number (1)
    deq = d0*mult**(1/3)  # Compact-equivalent size (nm)
    phi = n0*1e15*pi/6*(d0*1e-9)**3  # Solids volume fraction (1)
    return {
        'Collision clock (1)': clock,
        'Remaining count (10¹⁵ m⁻³)': n,
        'Count remaining (%)': frac,
        'Mean aggregation number (1)': mult,
        'Compact-equivalent size (nm)': deq,
        'Solids volume fraction (1)': phi,
    }

def model(n0, k, t, d0):
    # Ordered outputs for numerical sweeps
    return tuple(solve(n0, k, t, d0).values())

# n0: Initial count (10¹⁵ m⁻³) [0.5, 12]
# k: Effective kernel (10⁻¹⁷ m³/s) [0.1, 5]
# t: Elapsed time (s) [0, 300]
# d0: Initial diameter (nm) [10, 150]
CASE_A = [4, 2, 60, 40]
CASE_B = [4, 2, 180, 40]
CASE_C = [8, 1, 180, 40]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
