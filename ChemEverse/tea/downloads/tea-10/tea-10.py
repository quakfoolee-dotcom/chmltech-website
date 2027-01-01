# TEA10 · Discounted project cash flow
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(p, q, c, tax, w, s, r):
    if type(p) not in (int, float) or not 25 <= p <= 100:
        raise ValueError('Net price ($/kg) must be in [25, 100]')
    if type(q) not in (int, float) or not 10 <= q <= 108:
        raise ValueError('Shipments (t/y) must be in [10, 108]')
    if type(c) not in (int, float) or not 2000 <= c <= 14000:
        raise ValueError('Installed capital ($k) must be in [2000, 14000]')
    if type(tax) not in (int, float) or not 0 <= tax <= 0.45:
        raise ValueError('Cash tax rate (fraction) must be in [0, 0.45]')
    if type(w) not in (int, float) or not -500 <= w <= 800:
        raise ValueError('Working capital increase ($k) must be in [-500, 800]')
    if type(s) not in (int, float) or not 0 <= s <= 400:
        raise ValueError('Sustaining outlay ($k) must be in [0, 400]')
    if type(r) not in (int, float) or not 0.01 <= r <= 0.3:
        raise ValueError('Real discount rate (fraction) must be in [0.01, 0.3]')
    op = q*(p-18/.675)-1800  # Operating surplus ($k/y)
    dep = c/10  # Depreciation ($k/y)
    profit = op-dep  # Operating income ($k/y)
    due = max(0,profit)*tax  # Cash tax ($k/y)
    flow = op-due-w-s  # Annual project cash ($k)
    pv = flow/(1+r)  # Value one year earlier ($k)
    return {
        'Operating surplus ($k/y)': op,
        'Depreciation ($k/y)': dep,
        'Operating income ($k/y)': profit,
        'Cash tax ($k/y)': due,
        'Annual project cash ($k)': flow,
        'Value one year earlier ($k)': pv,
    }

def model(p, q, c, tax, w, s, r):
    # Ordered outputs for numerical sweeps
    return tuple(solve(p, q, c, tax, w, s, r).values())

# p: Net price ($/kg) [25, 100]
# q: Shipments (t/y) [10, 108]
# c: Installed capital ($k) [2000, 14000]
# tax: Cash tax rate (fraction) [0, 0.45]
# w: Working capital increase ($k) [-500, 800]
# s: Sustaining outlay ($k) [0, 400]
# r: Real discount rate (fraction) [0.01, 0.3]
CASE_A = [52, 90, 8000, 0.25, 0, 100, 0.1]
CASE_B = [74, 90, 8000, 0.25, 0, 100, 0.1]
CASE_C = [52, 45, 8000, 0.25, 255.616438356, 100, 0.1]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
