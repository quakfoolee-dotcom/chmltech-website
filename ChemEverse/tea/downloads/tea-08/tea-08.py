# TEA08 · Operating cost drivers
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(f, m, e, p, w, t, r, h):
    if type(f) not in (int, float) or not 30 <= f <= 200:
        raise ValueError('Dry feed (t/y) must be in [30, 200]')
    if type(m) not in (int, float) or not 5 <= m <= 25:
        raise ValueError('Materials ($/kg feed) must be in [5, 25]')
    if type(e) not in (int, float) or not 1000 <= e <= 25000:
        raise ValueError('Electricity (kWh/t feed) must be in [1000, 25000]')
    if type(p) not in (int, float) or not 0.05 <= p <= 0.4:
        raise ValueError('Tariff ($/kWh) must be in [0.05, 0.4]')
    if type(w) not in (int, float) or not 0.1 <= w <= 5:
        raise ValueError('Waste ratio (t/t feed) must be in [0.1, 5]')
    if type(t) not in (int, float) or not 50 <= t <= 900:
        raise ValueError('Treatment ($/t waste) must be in [50, 900]')
    if type(r) not in (int, float) or not 0 <= r <= 2:
        raise ValueError('Consumables ($/kg feed) must be in [0, 2]')
    if type(h) not in (int, float) or not 800 <= h <= 3000:
        raise ValueError('Fixed burden ($k/y) must be in [800, 3000]')
    energy = e*p/1000  # Electricity cost ($/kg feed)
    waste = w*t/1000  # Disposal cost ($/kg feed)
    ratev = m+energy+waste+r  # Variable rate ($/kg feed)
    cash = f*ratev  # Variable spend ($k/y)
    op = cash+h  # Operating cost ($k/y)
    unit = op/f  # Average cost ($/kg feed)
    return {
        'Electricity cost ($/kg feed)': energy,
        'Disposal cost ($/kg feed)': waste,
        'Variable rate ($/kg feed)': ratev,
        'Variable spend ($k/y)': cash,
        'Operating cost ($k/y)': op,
        'Average cost ($/kg feed)': unit,
    }

def model(f, m, e, p, w, t, r, h):
    # Ordered outputs for numerical sweeps
    return tuple(solve(f, m, e, p, w, t, r, h).values())

# f: Dry feed (t/y) [30, 200]
# m: Materials ($/kg feed) [5, 25]
# e: Electricity (kWh/t feed) [1000, 25000]
# p: Tariff ($/kWh) [0.05, 0.4]
# w: Waste ratio (t/t feed) [0.1, 5]
# t: Treatment ($/t waste) [50, 900]
# r: Consumables ($/kg feed) [0, 2]
# h: Fixed burden ($k/y) [800, 3000]
CASE_A = [133.33333333333334, 15, 10000, 0.15, 2, 500, 0.5, 1800]
CASE_B = [133.33333333333334, 15, 10000, 0.3, 2, 500, 0.5, 1800]
CASE_C = [75, 15, 10000, 0.15, 2, 500, 0.5, 1800]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
