# TEA20 · Investment committee defence
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(p, d, lag, t, c, g, h):
    if type(p) not in (int, float) or not 38 <= p <= 95:
        raise ValueError('Net price ($/kg) must be in [38, 95]')
    if type(d) not in (int, float) or not 20 <= d <= 108:
        raise ValueError('Orders (t/y) must be in [20, 108]')
    if type(lag) not in (int, float) or not 0 <= lag <= 5:
        raise ValueError('Lost selling time (y) must be in [0, 5]')
    if type(t) not in (int, float) or not 30 <= t <= 65:
        raise ValueError('Toll price ($/kg) must be in [30, 65]')
    if type(c) not in (int, float) or not 2000 <= c <= 14000:
        raise ValueError('Plant capital ($k) must be in [2000, 14000]')
    if type(g) not in (int, float) or not 0 <= g <= 4000:
        raise ValueError('Demo continuation PV ($k) must be in [0, 4000]')
    if type(h) not in (int, float) or not 50 <= h <= 1800:
        raise ValueError('Demo and delay cost ($k) must be in [50, 1800]')
    ann = (1-1.1**(-10))/.1  # Full annuity (y)
    active = ann-(1-1.1**(-lag))/.1  # Sales annuity (y)
    own = active*d*(p-18/.675)-1800*ann-c  # Build NPV ($k)
    toll = active*(d*p-max(60,d)*t)-150*ann  # Toll NPV ($k)
    demo = g-h  # Staged demo NPV ($k)
    other = max(0,toll,demo)  # Best alternative ($k)
    advantage = own-other  # Build advantage ($k)
    return {
        'Full annuity (y)': ann,
        'Sales annuity (y)': active,
        'Build NPV ($k)': own,
        'Toll NPV ($k)': toll,
        'Staged demo NPV ($k)': demo,
        'Best alternative ($k)': other,
        'Build advantage ($k)': advantage,
    }

def model(p, d, lag, t, c, g, h):
    # Ordered outputs for numerical sweeps
    return tuple(solve(p, d, lag, t, c, g, h).values())

# p: Net price ($/kg) [38, 95]
# d: Orders (t/y) [20, 108]
# lag: Lost selling time (y) [0, 5]
# t: Toll price ($/kg) [30, 65]
# c: Plant capital ($k) [2000, 14000]
# g: Demo continuation PV ($k) [0, 4000]
# h: Demo and delay cost ($k) [50, 1800]
CASE_A = [52, 90, 0, 42, 8000, 1170, 350]
CASE_B = [82, 108, 0, 60, 8000, 1170, 350]
CASE_C = [52, 90, 2, 42, 8000, 1170, 350]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
