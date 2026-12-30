# NAN10 · Nanoparticle dispersion and aggregation kinetics
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(n0, mu, alpha, time):
    if not 0.2 <= n0 <= 10:
        raise ValueError('Initial number (10^15 m⁻³) must be in [0.2, 10]')
    if not 0.5 <= mu <= 8:
        raise ValueError('Liquid viscosity (mPa·s) must be in [0.5, 8]')
    if not 0 <= alpha <= 1:
        raise ValueError('Sticking efficiency (fraction) must be in [0, 1]')
    if not 0 <= time <= 1800:
        raise ValueError('Hold time (s) must be in [0, 1800]')
    beta = 8*1.380649e-23*298/(3*mu/1000)  # Encounter kernel (m³/s)
    exposure = alpha*beta*n0*1e15*time/2  # Aggregation exposure (1)
    frac = 1/(1+exposure)  # Remaining number fraction (1)
    number = n0*frac  # Object concentration (10^15 m⁻³)
    diam = (1/frac)**(1/3)  # Volume-equivalent size ratio (1)
    return {
        'Encounter kernel (m³/s)': beta,
        'Aggregation exposure (1)': exposure,
        'Remaining number fraction (1)': frac,
        'Object concentration (10^15 m⁻³)': number,
        'Volume-equivalent size ratio (1)': diam,
    }

def model(n0, mu, alpha, time):
    # Ordered outputs for numerical sweeps
    return tuple(solve(n0, mu, alpha, time).values())

# n0: Initial number (10^15 m⁻³) [0.2, 10]
# mu: Liquid viscosity (mPa·s) [0.5, 8]
# alpha: Sticking efficiency (fraction) [0, 1]
# time: Hold time (s) [0, 1800]
CASE_A = [3, 1.5, 0.2, 600]
CASE_B = [3, 1.5, 0.8, 600]
CASE_C = [3, 4.5, 0.2, 600]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
