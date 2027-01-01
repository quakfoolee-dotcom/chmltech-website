# TEA16 · Value of pilot information
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(sens, spec, p, g, l, c, h):
    if type(sens) not in (int, float) or not 0.5 <= sens <= 1:
        raise ValueError('Sensitivity (fraction) must be in [0.5, 1]')
    if type(spec) not in (int, float) or not 0.5 <= spec <= 1:
        raise ValueError('Specificity (fraction) must be in [0.5, 1]')
    if type(p) not in (int, float) or not 0.05 <= p <= 0.95:
        raise ValueError('Prior success (fraction) must be in [0.05, 0.95]')
    if type(g) not in (int, float) or not 100 <= g <= 7000:
        raise ValueError('Success gain ($k) must be in [100, 7000]')
    if type(l) not in (int, float) or not 100 <= l <= 7000:
        raise ValueError('Failure loss magnitude ($k) must be in [100, 7000]')
    if type(c) not in (int, float) or not 0 <= c <= 1500:
        raise ValueError('Pilot expense ($k) must be in [0, 1500]')
    if type(h) not in (int, float) or not 0 <= h <= 1800:
        raise ValueError('Delay cost ($k) must be in [0, 1800]')
    now = max(0,p*g-(1-p)*l)  # Best immediate value ($k)
    pos = p*sens*g-(1-p)*(1-spec)*l  # Positive branch contribution ($k)
    neg = p*(1-sens)*g-(1-p)*spec*l  # Negative branch contribution ($k)
    after = max(0,pos)+max(0,neg)  # Value with signal ($k)
    info = after-now  # Sample information value ($k)
    net = info-c-h  # Net pilot value ($k)
    return {
        'Best immediate value ($k)': now,
        'Positive branch contribution ($k)': pos,
        'Negative branch contribution ($k)': neg,
        'Value with signal ($k)': after,
        'Sample information value ($k)': info,
        'Net pilot value ($k)': net,
    }

def model(sens, spec, p, g, l, c, h):
    # Ordered outputs for numerical sweeps
    return tuple(solve(sens, spec, p, g, l, c, h).values())

# sens: Sensitivity (fraction) [0.5, 1]
# spec: Specificity (fraction) [0.5, 1]
# p: Prior success (fraction) [0.05, 0.95]
# g: Success gain ($k) [100, 7000]
# l: Failure loss magnitude ($k) [100, 7000]
# c: Pilot expense ($k) [0, 1500]
# h: Delay cost ($k) [0, 1800]
CASE_A = [0.9, 0.85, 0.4, 4000, 3000, 250, 100]
CASE_B = [0.55, 0.55, 0.4, 4000, 3000, 250, 100]
CASE_C = [0.9, 0.85, 0.4, 4000, 3000, 250, 1400]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
