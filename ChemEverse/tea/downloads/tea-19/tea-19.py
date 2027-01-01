# TEA19 · Demonstration and offtake terms
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(lag, m, o, a, p, k):
    if type(lag) not in (int, float) or not 0 <= lag <= 12:
        raise ValueError('Approval delay (months) must be in [0, 12]')
    if type(m) not in (int, float) or not 10 <= m <= 120:
        raise ValueError('Annual minimum (t/y) must be in [10, 120]')
    if type(o) not in (int, float) or not 0 <= o <= 130:
        raise ValueError('Annual call-off rate (t/y) must be in [0, 130]')
    if type(a) not in (int, float) or not 10 <= a <= 130:
        raise ValueError('Supply rate (t/y) must be in [10, 130]')
    if type(p) not in (int, float) or not 25 <= p <= 90:
        raise ValueError('Net price ($/kg) must be in [25, 90]')
    if type(k) not in (int, float) or not 0 <= k <= 1:
        raise ValueError('Shortfall payment (fraction) must be in [0, 1]')
    active = (12-lag)/12  # Contract share (fraction)
    sold = min(o,a)*active  # Delivered mass (t)
    floorq = min(m,a)*active  # Eligible floor (t)
    short = max(0,floorq-sold)  # Covered shortfall (t)
    pay = short*k*p  # Shortfall proceeds ($k)
    cash = sold*p+pay  # Year-one receipts ($k)
    return {
        'Contract share (fraction)': active,
        'Delivered mass (t)': sold,
        'Eligible floor (t)': floorq,
        'Covered shortfall (t)': short,
        'Shortfall proceeds ($k)': pay,
        'Year-one receipts ($k)': cash,
    }

def model(lag, m, o, a, p, k):
    # Ordered outputs for numerical sweeps
    return tuple(solve(lag, m, o, a, p, k).values())

# lag: Approval delay (months) [0, 12]
# m: Annual minimum (t/y) [10, 120]
# o: Annual call-off rate (t/y) [0, 130]
# a: Supply rate (t/y) [10, 130]
# p: Net price ($/kg) [25, 90]
# k: Shortfall payment (fraction) [0, 1]
CASE_A = [0, 85, 60, 108, 52, 0.5]
CASE_B = [4, 85, 60, 108, 52, 0.5]
CASE_C = [0, 85, 60, 50, 52, 0.5]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
