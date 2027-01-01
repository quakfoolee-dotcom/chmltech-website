# TEA12 · Financing and funding gaps
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(leverage, c, r, cash, k):
    if type(leverage) not in (int, float) or not 0.05 <= leverage <= 0.8:
        raise ValueError('Debt share (fraction) must be in [0.05, 0.8]')
    if type(c) not in (int, float) or not 2000 <= c <= 14000:
        raise ValueError('Capital ($k) must be in [2000, 14000]')
    if type(r) not in (int, float) or not 0.01 <= r <= 0.18:
        raise ValueError('Coupon (fraction) must be in [0.01, 0.18]')
    if type(cash) not in (int, float) or not -1600 <= cash <= 2600:
        raise ValueError('Available cash ($k/y) must be in [-1600, 2600]')
    if type(k) not in (int, float) or not 1 <= k <= 2:
        raise ValueError('Required coverage (times) must be in [1, 2]')
    debt = leverage*c  # Opening loan ($k)
    principal = debt/5  # Annual principal ($k/y)
    interest = debt*r  # First interest ($k/y)
    service = principal+interest  # First service ($k/y)
    coverage = cash/service  # Signed DSCR (times)
    gap = max(0,k*service-cash)  # Covenant shortfall ($k/y)
    return {
        'Opening loan ($k)': debt,
        'Annual principal ($k/y)': principal,
        'First interest ($k/y)': interest,
        'First service ($k/y)': service,
        'Signed DSCR (times)': coverage,
        'Covenant shortfall ($k/y)': gap,
    }

def model(leverage, c, r, cash, k):
    # Ordered outputs for numerical sweeps
    return tuple(solve(leverage, c, r, cash, k).values())

# leverage: Debt share (fraction) [0.05, 0.8]
# c: Capital ($k) [2000, 14000]
# r: Coupon (fraction) [0.01, 0.18]
# cash: Available cash ($k/y) [-1600, 2600]
# k: Required coverage (times) [1, 2]
CASE_A = [0.4, 8000, 0.06, -1015.616438356, 1.25]
CASE_B = [0.4, 8000, 0.06, 380, 1.25]
CASE_C = [0.2, 8000, 0.06, 380, 1.25]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
