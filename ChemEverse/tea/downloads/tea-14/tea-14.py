# TEA14 · Correlated uncertainty
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(rho, x, y, m, s, r):
    if type(rho) not in (int, float) or not -0.95 <= rho <= 0.95:
        raise ValueError('Shock correlation (1) must be in [-0.95, 0.95]')
    if type(x) not in (int, float) or not 1 <= x <= 15:
        raise ValueError('Price SD ($/kg sold) must be in [1, 15]')
    if type(y) not in (int, float) or not 1 <= y <= 15:
        raise ValueError('Cost SD ($/kg sold) must be in [1, 15]')
    if type(m) not in (int, float) or not -6000 <= m <= 6000:
        raise ValueError('Mean NPV ($k) must be in [-6000, 6000]')
    if type(s) not in (int, float) or not 30 <= s <= 120:
        raise ValueError('Annual sales (t/y) must be in [30, 120]')
    if type(r) not in (int, float) or not 0.02 <= r <= 0.2:
        raise ValueError('Discount rate (fraction) must be in [0.02, 0.2]')
    cov = rho*x*y  # Covariance ($²/kg²)
    sd = sqrt(x**2+y**2-2*cov)  # Margin SD ($/kg)
    factor = (1-(1+r)**(-10))/r  # Present worth factor (y)
    sig = sd*s*factor  # NPV SD ($k)
    z = m/sig  # Distance above zero (1)
    risk = 1/(1+exp(1.702*z))  # Approximate loss probability (fraction)
    return {
        'Covariance ($²/kg²)': cov,
        'Margin SD ($/kg)': sd,
        'Present worth factor (y)': factor,
        'NPV SD ($k)': sig,
        'Distance above zero (1)': z,
        'Approximate loss probability (fraction)': risk,
    }

def model(rho, x, y, m, s, r):
    # Ordered outputs for numerical sweeps
    return tuple(solve(rho, x, y, m, s, r).values())

# rho: Shock correlation (1) [-0.95, 0.95]
# x: Price SD ($/kg sold) [1, 15]
# y: Cost SD ($/kg sold) [1, 15]
# m: Mean NPV ($k) [-6000, 6000]
# s: Annual sales (t/y) [30, 120]
# r: Discount rate (fraction) [0.02, 0.2]
CASE_A = [0, 6, 5, 1500, 90, 0.1]
CASE_B = [-0.75, 6, 5, 1500, 90, 0.1]
CASE_C = [0.75, 6, 5, 1500, 90, 0.1]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
