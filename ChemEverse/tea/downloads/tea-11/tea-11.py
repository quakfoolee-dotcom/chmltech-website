# TEA11 · Minimum selling price
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(d, a, y, q, p, c, r):
    if type(d) not in (int, float) or not 30 <= d <= 160:
        raise ValueError('Orders (t/y) must be in [30, 160]')
    if type(a) not in (int, float) or not 0.5 <= a <= 1:
        raise ValueError('Availability (fraction) must be in [0.5, 1]')
    if type(y) not in (int, float) or not 0.5 <= y <= 0.95:
        raise ValueError('Yield (fraction) must be in [0.5, 0.95]')
    if type(q) not in (int, float) or not 0.6 <= q <= 1:
        raise ValueError('Acceptance (fraction) must be in [0.6, 1]')
    if type(p) not in (int, float) or not 35 <= p <= 90:
        raise ValueError('Net price ($/kg) must be in [35, 90]')
    if type(c) not in (int, float) or not 2000 <= c <= 14000:
        raise ValueError('Capital ($k) must be in [2000, 14000]')
    if type(r) not in (int, float) or not 0.01 <= r <= 0.25:
        raise ValueError('Real hurdle (fraction) must be in [0.01, 0.25]')
    cap = 200*a*y*q  # Potential release (t/y)
    sales = min(d,cap)  # Shipments (t/y)
    feed = sales/(y*q)  # Feed consumed (t/y)
    op = feed*18+1800  # Cash costs ($k/y)
    cash = sales*p-op  # Operating surplus ($k/y)
    crf = r/(1-(1+r)**(-10))  # Capital recovery factor (1/y)
    charge = c*crf  # Capital recovery ($k/y)
    msp = (op+charge)/sales  # Required price ($/kg)
    gap = cash-charge  # Annual excess ($k/y)
    return {
        'Potential release (t/y)': cap,
        'Shipments (t/y)': sales,
        'Feed consumed (t/y)': feed,
        'Cash costs ($k/y)': op,
        'Operating surplus ($k/y)': cash,
        'Capital recovery factor (1/y)': crf,
        'Capital recovery ($k/y)': charge,
        'Required price ($/kg)': msp,
        'Annual excess ($k/y)': gap,
    }

def model(d, a, y, q, p, c, r):
    # Ordered outputs for numerical sweeps
    return tuple(solve(d, a, y, q, p, c, r).values())

# d: Orders (t/y) [30, 160]
# a: Availability (fraction) [0.5, 1]
# y: Yield (fraction) [0.5, 0.95]
# q: Acceptance (fraction) [0.6, 1]
# p: Net price ($/kg) [35, 90]
# c: Capital ($k) [2000, 14000]
# r: Real hurdle (fraction) [0.01, 0.25]
CASE_A = [90, 0.8, 0.75, 0.9, 52, 8000, 0.1]
CASE_B = [108, 0.8, 0.75, 0.9, 52, 8000, 0.1]
CASE_C = [90, 0.8, 0.75, 0.9, 65, 8000, 0.1]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
