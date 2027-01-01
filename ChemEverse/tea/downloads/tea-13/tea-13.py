# TEA13 · Reverse techno-economic analysis
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(p, s, vv, q, c, r):
    if type(p) not in (int, float) or not 40 <= p <= 95:
        raise ValueError('Customer price ($/kg) must be in [40, 95]')
    if type(s) not in (int, float) or not 60 <= s <= 108:
        raise ValueError('Sales (t/y) must be in [60, 108]')
    if type(vv) not in (int, float) or not 10 <= vv <= 20:
        raise ValueError('Feed cost ($/kg feed) must be in [10, 20]')
    if type(q) not in (int, float) or not 0.8 <= q <= 1:
        raise ValueError('On-spec share (fraction) must be in [0.8, 1]')
    if type(c) not in (int, float) or not 3000 <= c <= 10000:
        raise ValueError('Proposed investment ($k) must be in [3000, 10000]')
    if type(r) not in (int, float) or not 0.04 <= r <= 0.15:
        raise ValueError('Discount rate (fraction) must be in [0.04, 0.15]')
    crf = r/(1-(1+r)**(-10))  # Recovery factor (1/y)
    cash = s*(p-vv/(.75*q))-1800  # Available surplus ($k/y)
    ceiling = cash/crf  # Signed capital ceiling ($k)
    budget = s*p-1800-c*crf  # Feed budget ($k/y)
    miny = s/(160*q)  # Minimum capacity yield (fraction)
    need = s*vv/q  # Burden at perfect yield ($k/y)
    margin = budget-need  # Best yield margin ($k/y)
    return {
        'Recovery factor (1/y)': crf,
        'Available surplus ($k/y)': cash,
        'Signed capital ceiling ($k)': ceiling,
        'Feed budget ($k/y)': budget,
        'Minimum capacity yield (fraction)': miny,
        'Burden at perfect yield ($k/y)': need,
        'Best yield margin ($k/y)': margin,
    }

def model(p, s, vv, q, c, r):
    # Ordered outputs for numerical sweeps
    return tuple(solve(p, s, vv, q, c, r).values())

# p: Customer price ($/kg) [40, 95]
# s: Sales (t/y) [60, 108]
# vv: Feed cost ($/kg feed) [10, 20]
# q: On-spec share (fraction) [0.8, 1]
# c: Proposed investment ($k) [3000, 10000]
# r: Discount rate (fraction) [0.04, 0.15]
CASE_A = [52, 90, 18, 0.9, 8000, 0.1]
CASE_B = [66, 90, 18, 0.9, 8000, 0.1]
CASE_C = [52, 90, 12, 0.9, 8000, 0.1]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
