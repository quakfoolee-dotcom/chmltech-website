# TEA18 · Technology and adoption readiness
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(b, a, vv, s, h, f):
    if type(b) not in (int, float) or not 1 <= b <= 24:
        raise ValueError('Customer test (months) must be in [1, 24]')
    if type(a) not in (int, float) or not 1 <= a <= 18:
        raise ValueError('Demonstration (months) must be in [1, 18]')
    if type(vv) not in (int, float) or not 0 <= vv <= 10:
        raise ValueError('Supplier audit (months) must be in [0, 10]')
    if type(s) not in (int, float) or not 1 <= s <= 24:
        raise ValueError('Site readiness (months) must be in [1, 24]')
    if type(h) not in (int, float) or not 10 <= h <= 350:
        raise ValueError('Monthly burn ($k/month) must be in [10, 350]')
    if type(f) not in (int, float) or not 100 <= f <= 3500:
        raise ValueError('Funds on hand ($k) must be in [100, 3500]')
    tech = a+vv  # Technical path (months)
    start = max(tech,s,b)  # First shipment (months)
    slack = start-b  # Buyer float (months)
    spend = h*start  # Pre-release cost ($k)
    gap = max(0,spend-f)  # Funding gap ($k)
    return {
        'Technical path (months)': tech,
        'First shipment (months)': start,
        'Buyer float (months)': slack,
        'Pre-release cost ($k)': spend,
        'Funding gap ($k)': gap,
    }

def model(b, a, vv, s, h, f):
    # Ordered outputs for numerical sweeps
    return tuple(solve(b, a, vv, s, h, f).values())

# b: Customer test (months) [1, 24]
# a: Demonstration (months) [1, 18]
# vv: Supplier audit (months) [0, 10]
# s: Site readiness (months) [1, 24]
# h: Monthly burn ($k/month) [10, 350]
# f: Funds on hand ($k) [100, 3500]
CASE_A = [8, 6, 4, 9, 120, 1350]
CASE_B = [16, 6, 4, 9, 120, 1350]
CASE_C = [8, 6, 4, 20, 120, 1350]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
