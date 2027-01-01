# TEA04 · From feed to invoiced sales
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(a, d, f, y, q):
    if type(a) not in (int, float) or not 0.4 <= a <= 1:
        raise ValueError('Availability (fraction) must be in [0.4, 1]')
    if type(d) not in (int, float) or not 20 <= d <= 180:
        raise ValueError('Orders (t/y) must be in [20, 180]')
    if type(f) not in (int, float) or not 100 <= f <= 300:
        raise ValueError('Dry nameplate (t/y) must be in [100, 300]')
    if type(y) not in (int, float) or not 0.4 <= y <= 0.98:
        raise ValueError('Dry product yield (fraction) must be in [0.4, 0.98]')
    if type(q) not in (int, float) or not 0.6 <= q <= 1:
        raise ValueError('On-spec share (fraction) must be in [0.6, 1]')
    cap = f*a*y*q  # Saleable capacity (t/y)
    sales = min(cap,d)  # Shipments (t/y)
    feed = sales/(y*q)  # Dry feed used (t/y)
    loss = feed*(1-y)  # Process loss (t/y)
    reject = feed*y*(1-q)  # Off-spec solids (t/y)
    idle = f*a-feed  # Idle feed capacity (t/y)
    return {
        'Saleable capacity (t/y)': cap,
        'Shipments (t/y)': sales,
        'Dry feed used (t/y)': feed,
        'Process loss (t/y)': loss,
        'Off-spec solids (t/y)': reject,
        'Idle feed capacity (t/y)': idle,
    }

def model(a, d, f, y, q):
    # Ordered outputs for numerical sweeps
    return tuple(solve(a, d, f, y, q).values())

# a: Availability (fraction) [0.4, 1]
# d: Orders (t/y) [20, 180]
# f: Dry nameplate (t/y) [100, 300]
# y: Dry product yield (fraction) [0.4, 0.98]
# q: On-spec share (fraction) [0.6, 1]
CASE_A = [0.8, 90, 200, 0.75, 0.9]
CASE_B = [0.95, 90, 200, 0.75, 0.9]
CASE_C = [0.8, 135, 200, 0.75, 0.9]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
