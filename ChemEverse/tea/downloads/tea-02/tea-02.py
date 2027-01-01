# TEA02 · Customer qualification
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(mu, s, e, t, h, n):
    if type(mu) not in (int, float) or not 8 <= mu <= 16:
        raise ValueError('Mean conductivity (S/m) must be in [8, 16]')
    if type(s) not in (int, float) or not 0.3 <= s <= 3:
        raise ValueError('Process SD (S/m) must be in [0.3, 3]')
    if type(e) not in (int, float) or not 0.05 <= e <= 1.5:
        raise ValueError('Gauge SD (S/m) must be in [0.05, 1.5]')
    if type(t) not in (int, float) or not 8 <= t <= 14:
        raise ValueError('Lower limit (S/m) must be in [8, 14]')
    if type(h) not in (int, float) or not 0.5 <= h <= 1:
        raise ValueError('Purity pass (fraction) must be in [0.5, 1]')
    if type(n) not in (int, float) or not 10 <= n <= 200:
        raise ValueError('Annual lot rate (lots/y) must be in [10, 200]')
    sd = sqrt(s**2+e**2)  # Measured SD (S/m)
    z = (mu-t)/sd  # Standard margin (1)
    cond = 1/(1+exp(-1.702*z))  # Conductivity pass estimate (fraction)
    prob = cond*h  # Joint release estimate (fraction)
    lots = prob*n  # Expected releases (lots/y)
    return {
        'Measured SD (S/m)': sd,
        'Standard margin (1)': z,
        'Conductivity pass estimate (fraction)': cond,
        'Joint release estimate (fraction)': prob,
        'Expected releases (lots/y)': lots,
    }

def model(mu, s, e, t, h, n):
    # Ordered outputs for numerical sweeps
    return tuple(solve(mu, s, e, t, h, n).values())

# mu: Mean conductivity (S/m) [8, 16]
# s: Process SD (S/m) [0.3, 3]
# e: Gauge SD (S/m) [0.05, 1.5]
# t: Lower limit (S/m) [8, 14]
# h: Purity pass (fraction) [0.5, 1]
# n: Annual lot rate (lots/y) [10, 200]
CASE_A = [12, 1, 0.5, 10, 0.98, 100]
CASE_B = [12, 2, 0.5, 10, 0.98, 100]
CASE_C = [12, 1, 0.1, 11.5, 0.98, 100]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
