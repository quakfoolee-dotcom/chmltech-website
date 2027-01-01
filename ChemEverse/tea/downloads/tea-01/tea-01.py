# TEA01 · Decision and reference case
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(u, p, a, vv, b, r):
    if type(u) not in (int, float) or not 0.1 <= u <= 6:
        raise ValueError('Candidate dose (g/attempt) must be in [0.1, 6]')
    if type(p) not in (int, float) or not 20 <= p <= 100:
        raise ValueError('Candidate price ($/kg) must be in [20, 100]')
    if type(a) not in (int, float) or not 0.6 <= a <= 1:
        raise ValueError('Acceptance (fraction) must be in [0.6, 1]')
    if type(vv) not in (int, float) or not 1 <= vv <= 8:
        raise ValueError('Reference dose (g/attempt) must be in [1, 8]')
    if type(b) not in (int, float) or not 10 <= b <= 70:
        raise ValueError('Reference price ($/kg) must be in [10, 70]')
    if type(r) not in (int, float) or not 0.6 <= r <= 1:
        raise ValueError('Reference acceptance (fraction) must be in [0.6, 1]')
    mass = u/a  # Effective dose (g/good part)
    cost = mass*p/1000  # Candidate spend ($/good part)
    ref = vv*b/(1000*r)  # Incumbent spend ($/good part)
    delta = ref-cost  # Saving ($/good part)
    limit = ref*1000/mass  # Price ceiling ($/kg)
    return {
        'Effective dose (g/good part)': mass,
        'Candidate spend ($/good part)': cost,
        'Incumbent spend ($/good part)': ref,
        'Saving ($/good part)': delta,
        'Price ceiling ($/kg)': limit,
    }

def model(u, p, a, vv, b, r):
    # Ordered outputs for numerical sweeps
    return tuple(solve(u, p, a, vv, b, r).values())

# u: Candidate dose (g/attempt) [0.1, 6]
# p: Candidate price ($/kg) [20, 100]
# a: Acceptance (fraction) [0.6, 1]
# vv: Reference dose (g/attempt) [1, 8]
# b: Reference price ($/kg) [10, 70]
# r: Reference acceptance (fraction) [0.6, 1]
CASE_A = [1.2, 52, 0.96, 2, 31, 0.95]
CASE_B = [0.8, 64, 0.96, 2, 31, 0.95]
CASE_C = [1.2, 52, 0.75, 2, 31, 0.95]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
