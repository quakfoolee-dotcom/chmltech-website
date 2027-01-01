# TEA15 · Economics and life-cycle impacts
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(grid, a, b, c, d, p):
    if type(grid) not in (int, float) or not 0.02 <= grid <= 0.7:
        raise ValueError('Grid intensity (t CO₂e/MWh) must be in [0.02, 0.7]')
    if type(a) not in (int, float) or not 0.5 <= a <= 2:
        raise ValueError('Reference electricity use (MWh/t) must be in [0.5, 2]')
    if type(b) not in (int, float) or not 2 <= b <= 4:
        raise ValueError('New electricity use (MWh/t) must be in [2, 4]')
    if type(c) not in (int, float) or not 500 <= c <= 1800:
        raise ValueError('Reference cost ($/t) must be in [500, 1800]')
    if type(d) not in (int, float) or not 600 <= d <= 2200:
        raise ValueError('New cost ($/t) must be in [600, 2200]')
    if type(p) not in (int, float) or not 0 <= p <= 500:
        raise ValueError('Carbon value ($/t CO₂e) must be in [0, 500]')
    ref = 4+a*grid  # Reference footprint (t CO₂e/t)
    alt = 1+b*grid  # New footprint (t CO₂e/t)
    avoid = ref-alt  # Avoided emissions (t CO₂e/t)
    extra = d-c  # Incremental cost ($/t)
    mac = extra/avoid  # Abatement cost ($/t CO₂e)
    value = p*avoid-extra  # Net carbon benefit ($/t)
    return {
        'Reference footprint (t CO₂e/t)': ref,
        'New footprint (t CO₂e/t)': alt,
        'Avoided emissions (t CO₂e/t)': avoid,
        'Incremental cost ($/t)': extra,
        'Abatement cost ($/t CO₂e)': mac,
        'Net carbon benefit ($/t)': value,
    }

def model(grid, a, b, c, d, p):
    # Ordered outputs for numerical sweeps
    return tuple(solve(grid, a, b, c, d, p).values())

# grid: Grid intensity (t CO₂e/MWh) [0.02, 0.7]
# a: Reference electricity use (MWh/t) [0.5, 2]
# b: New electricity use (MWh/t) [2, 4]
# c: Reference cost ($/t) [500, 1800]
# d: New cost ($/t) [600, 2200]
# p: Carbon value ($/t CO₂e) [0, 500]
CASE_A = [0.15, 1, 3, 1000, 1250, 100]
CASE_B = [0.55, 1, 3, 1000, 1250, 100]
CASE_C = [0.15, 1, 2.2, 1000, 1120, 100]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
