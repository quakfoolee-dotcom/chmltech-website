# TEA06 · Capital cost and scope
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(fx, q, k, f, o, t, u):
    if type(fx) not in (int, float) or not 1 <= fx <= 1.8:
        raise ValueError('Conversion (CAD/USD) must be in [1, 1.8]')
    if type(q) not in (int, float) or not 500 <= q <= 4000:
        raise ValueError('Quote (US$k) must be in [500, 4000]')
    if type(k) not in (int, float) or not 0.8 <= k <= 1.6:
        raise ValueError('Index ratio (1) must be in [0.8, 1.6]')
    if type(f) not in (int, float) or not 1 <= f <= 3:
        raise ValueError('Installed factor (1) must be in [1, 3]')
    if type(o) not in (int, float) or not 0 <= o <= 3000:
        raise ValueError('Site services ($k) must be in [0, 3000]')
    if type(t) not in (int, float) or not 0 <= t <= 0.4:
        raise ValueError('Contingency (fraction) must be in [0, 0.4]')
    if type(u) not in (int, float) or not 0 <= u <= 1000:
        raise ValueError('Owner cost ($k) must be in [0, 1000]')
    eqp = q*k*fx  # Updated purchase ($k)
    inside = eqp*f  # Installed process ($k)
    base = inside+o  # Estimated field cost ($k)
    reserve = base*t  # Contingency ($k)
    total = base+reserve+u  # Initial investment ($k)
    return {
        'Updated purchase ($k)': eqp,
        'Installed process ($k)': inside,
        'Estimated field cost ($k)': base,
        'Contingency ($k)': reserve,
        'Initial investment ($k)': total,
    }

def model(fx, q, k, f, o, t, u):
    # Ordered outputs for numerical sweeps
    return tuple(solve(fx, q, k, f, o, t, u).values())

# fx: Conversion (CAD/USD) [1, 1.8]
# q: Quote (US$k) [500, 4000]
# k: Index ratio (1) [0.8, 1.6]
# f: Installed factor (1) [1, 3]
# o: Site services ($k) [0, 3000]
# t: Contingency (fraction) [0, 0.4]
# u: Owner cost ($k) [0, 1000]
CASE_A = [1.25, 2000, 1.2, 2, 1000, 0.1, 300]
CASE_B = [1.5, 2000, 1.2, 2, 1000, 0.1, 300]
CASE_C = [1.25, 2000, 1.2, 2, 1800, 0.15, 300]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
