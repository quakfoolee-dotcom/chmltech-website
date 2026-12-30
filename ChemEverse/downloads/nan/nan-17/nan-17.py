# NAN17 · Reactor modelling and scale-up of nanomaterial production
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(vol, flow, k):
    if not 0.1 <= vol <= 2:
        raise ValueError('Working volume (m³) must be in [0.1, 2]')
    if not 1 <= flow <= 60:
        raise ValueError('Feed flow (L/min) must be in [1, 60]')
    if not 0.1 <= k <= 6:
        raise ValueError('Apparent rate coefficient (h⁻¹) must be in [0.1, 6]')
    qh = flow*.06  # Feed flow (m³/h)
    tau = vol/qh  # Mean residence (h)
    da = k*tau  # Damköhler number (dimensionless)
    xc = 100*da/(1+da)  # Mixed conversion (%)
    xp = 100*(1-exp(-da))  # Plug-flow conversion (%)
    prod = 10*qh*xc/100  # Converted equivalent (kg/h)
    return {
        'Feed flow (m³/h)': qh,
        'Mean residence (h)': tau,
        'Damköhler number (dimensionless)': da,
        'Mixed conversion (%)': xc,
        'Plug-flow conversion (%)': xp,
        'Converted equivalent (kg/h)': prod,
    }

def model(vol, flow, k):
    # Ordered outputs for numerical sweeps
    return tuple(solve(vol, flow, k).values())

# vol: Working volume (m³) [0.1, 2]
# flow: Feed flow (L/min) [1, 60]
# k: Apparent rate coefficient (h⁻¹) [0.1, 6]
CASE_A = [0.6, 10, 2]
CASE_B = [1.2, 20, 2]
CASE_C = [1.2, 30, 2]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
