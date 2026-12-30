# NAN18 · Nanomaterial process safety, exposure measurement and quality assurance
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(pre, post, blank, air):
    if not 2 <= pre <= 12:
        raise ValueError('Initial sample analyte mass (µg) must be in [2, 12]')
    if not 1 <= post <= 10:
        raise ValueError('Follow-up analyte mass (µg) must be in [1, 10]')
    if not 0 <= blank <= 0.8:
        raise ValueError('Shared blank mass (µg) must be in [0, 0.8]')
    if not 0.5 <= air <= 3:
        raise ValueError('Matched sampled air volume (m³) must be in [0.5, 3]')
    c1 = (pre-blank)/air  # Initial corrected concentration (µg/m³)
    c2 = (post-blank)/air  # Follow-up corrected concentration (µg/m³)
    change = c1-c2  # Concentration reduction (µg/m³)
    red = 100*(1-c2/c1)  # Relative reduction (%)
    return {
        'Initial corrected concentration (µg/m³)': c1,
        'Follow-up corrected concentration (µg/m³)': c2,
        'Concentration reduction (µg/m³)': change,
        'Relative reduction (%)': red,
    }

def model(pre, post, blank, air):
    # Ordered outputs for numerical sweeps
    return tuple(solve(pre, post, blank, air).values())

# pre: Initial sample analyte mass (µg) [2, 12]
# post: Follow-up analyte mass (µg) [1, 10]
# blank: Shared blank mass (µg) [0, 0.8]
# air: Matched sampled air volume (m³) [0.5, 3]
CASE_A = [6, 1.6, 0.2, 1.2]
CASE_B = [6, 3, 0.2, 1.2]
CASE_C = [6, 7, 0.2, 1.2]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
