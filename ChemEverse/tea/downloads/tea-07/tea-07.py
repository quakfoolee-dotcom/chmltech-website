# TEA07 · First plant versus mature plant
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(n, r, c, f, u):
    if type(n) not in (int, float) or not 1 <= n <= 32:
        raise ValueError('Equivalent unit index (1) must be in [1, 32]')
    if type(r) not in (int, float) or not 0.65 <= r <= 1:
        raise ValueError('Learning ratio (fraction) must be in [0.65, 1]')
    if type(c) not in (int, float) or not 1000 <= c <= 9000:
        raise ValueError('Repeatable cost ($k) must be in [1000, 9000]')
    if type(f) not in (int, float) or not 0 <= f <= 5000:
        raise ValueError('Hardware floor ($k) must be in [0, 5000]')
    if type(u) not in (int, float) or not 0 <= u <= 2500:
        raise ValueError('One-time charge ($k) must be in [0, 2500]')
    b = log(r)/log(2)  # Learning exponent (1)
    mult = n**b  # Remaining fraction (1)
    rep = c*mult  # Repeatable amount ($k)
    total = f+rep+u  # Unit investment ($k)
    saved = c-rep  # Learning saving ($k)
    return {
        'Learning exponent (1)': b,
        'Remaining fraction (1)': mult,
        'Repeatable amount ($k)': rep,
        'Unit investment ($k)': total,
        'Learning saving ($k)': saved,
    }

def model(n, r, c, f, u):
    # Ordered outputs for numerical sweeps
    return tuple(solve(n, r, c, f, u).values())

# n: Equivalent unit index (1) [1, 32]
# r: Learning ratio (fraction) [0.65, 1]
# c: Repeatable cost ($k) [1000, 9000]
# f: Hardware floor ($k) [0, 5000]
# u: One-time charge ($k) [0, 2500]
CASE_A = [1, 0.85, 5000, 2000, 1000]
CASE_B = [4, 0.85, 5000, 2000, 0]
CASE_C = [4, 0.96, 5000, 2000, 0]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
