# TEA05 · Scale and equipment sizing
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(w, s, m, b, c, h, vv):
    if type(w) not in (int, float) or not 0.02 <= w <= 0.3:
        raise ValueError('Inlet solids (fraction) must be in [0.02, 0.3]')
    if type(s) not in (int, float) or not 10 <= s <= 90:
        raise ValueError('Dry throughput (kg/h) must be in [10, 90]')
    if type(m) not in (int, float) or not 0 <= m <= 0.15:
        raise ValueError('Powder water (fraction) must be in [0, 0.15]')
    if type(b) not in (int, float) or not 0.4 <= b <= 1:
        raise ValueError('Capacity exponent (1) must be in [0.4, 1]')
    if type(c) not in (int, float) or not 200 <= c <= 1500:
        raise ValueError('Reference cost ($k) must be in [200, 1500]')
    if type(h) not in (int, float) or not 0 <= h <= 500:
        raise ValueError('Isolated outage (h/y) must be in [0, 500]')
    if type(vv) not in (int, float) or not 5 <= vv <= 120:
        raise ValueError('Lost margin ($/kg dry) must be in [5, 120]')
    ev = s/w-s/(1-m)  # Evaporation load (kg/h)
    single = c*(ev/500)**b  # One dryer ($k)
    fleet = 4*c*(ev/2000)**b  # Four dryers ($k)
    premium = fleet-single  # Installed premium ($k)
    benefit = .75*h*s*vv/1000  # Avoided outage loss ($k/y)
    net = benefit-premium*.1/(1-1.1**(-10))  # Annual advantage ($k/y)
    return {
        'Evaporation load (kg/h)': ev,
        'One dryer ($k)': single,
        'Four dryers ($k)': fleet,
        'Installed premium ($k)': premium,
        'Avoided outage loss ($k/y)': benefit,
        'Annual advantage ($k/y)': net,
    }

def model(w, s, m, b, c, h, vv):
    # Ordered outputs for numerical sweeps
    return tuple(solve(w, s, m, b, c, h, vv).values())

# w: Inlet solids (fraction) [0.02, 0.3]
# s: Dry throughput (kg/h) [10, 90]
# m: Powder water (fraction) [0, 0.15]
# b: Capacity exponent (1) [0.4, 1]
# c: Reference cost ($k) [200, 1500]
# h: Isolated outage (h/y) [0, 500]
# vv: Lost margin ($/kg dry) [5, 120]
CASE_A = [0.05, 40, 0.04, 0.65, 800, 100, 25]
CASE_B = [0.12, 40, 0.04, 0.65, 800, 100, 25]
CASE_C = [0.05, 40, 0.04, 0.55, 800, 250, 45]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
