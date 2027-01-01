# TEA03 · Market volume and net price
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(delay, a, b, p, d, f):
    if type(delay) not in (int, float) or not 0 <= delay <= 12:
        raise ValueError('Qualification lag (months) must be in [0, 12]')
    if type(a) not in (int, float) or not 10 <= a <= 150:
        raise ValueError('Firm volume (t/y) must be in [10, 150]')
    if type(b) not in (int, float) or not 10 <= b <= 160:
        raise ValueError('New account rate (t/y) must be in [10, 160]')
    if type(p) not in (int, float) or not 30 <= p <= 100:
        raise ValueError('List price ($/kg) must be in [30, 100]')
    if type(d) not in (int, float) or not 0 <= d <= 0.3:
        raise ValueError('Rebate (fraction) must be in [0, 0.3]')
    if type(f) not in (int, float) or not 0 <= f <= 12:
        raise ValueError('Freight ($/kg) must be in [0, 12]')
    active = (12-delay)/12  # Trading share (fraction)
    vol = a+active*b  # Qualified demand (t/y)
    price = p*(1-d)-f  # Netback ($/kg)
    netrev = vol*price  # Plant revenue ($k/y)
    lost = b*(1-active)*price  # First-year sales gap ($k/y)
    return {
        'Trading share (fraction)': active,
        'Qualified demand (t/y)': vol,
        'Netback ($/kg)': price,
        'Plant revenue ($k/y)': netrev,
        'First-year sales gap ($k/y)': lost,
    }

def model(delay, a, b, p, d, f):
    # Ordered outputs for numerical sweeps
    return tuple(solve(delay, a, b, p, d, f).values())

# delay: Qualification lag (months) [0, 12]
# a: Firm volume (t/y) [10, 150]
# b: New account rate (t/y) [10, 160]
# p: List price ($/kg) [30, 100]
# d: Rebate (fraction) [0, 0.3]
# f: Freight ($/kg) [0, 12]
CASE_A = [6, 60, 60, 60, 0.1, 2]
CASE_B = [6, 60, 60, 60, 0.1, 6]
CASE_C = [10, 60, 90, 60, 0.15, 2]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
