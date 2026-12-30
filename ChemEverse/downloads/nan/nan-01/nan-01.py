# NAN01 · Nanomaterials and dimensional effects
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(d, rho, delta, acc):
    if not 10 <= d <= 150:
        raise ValueError('Particle diameter (nm) must be in [10, 150]')
    if not 1.5 <= rho <= 5:
        raise ValueError('Solid density (g/cm³) must be in [1.5, 5]')
    if not 0.3 <= delta <= 2:
        raise ValueError('Surface shell thickness (nm) must be in [0.3, 2]')
    if not 0.3 <= acc <= 1:
        raise ValueError('External area accessible (fraction) must be in [0.3, 1]')
    massp = rho*pi/6*(d*1e-7)**3  # Single-particle mass (g)
    np = 1/massp  # Particles per gram (g⁻¹)
    geo = 6000/(rho*d)  # Ideal external area (m²/g)
    area = acc*geo  # Accessible area (m²/g)
    shell = 100*(1-(1-2*delta/d)**3)  # Shell material (%)
    return {
        'Single-particle mass (g)': massp,
        'Particles per gram (g⁻¹)': np,
        'Ideal external area (m²/g)': geo,
        'Accessible area (m²/g)': area,
        'Shell material (%)': shell,
    }

def model(d, rho, delta, acc):
    # Ordered outputs for numerical sweeps
    return tuple(solve(d, rho, delta, acc).values())

# d: Particle diameter (nm) [10, 150]
# rho: Solid density (g/cm³) [1.5, 5]
# delta: Surface shell thickness (nm) [0.3, 2]
# acc: External area accessible (fraction) [0.3, 1]
CASE_A = [50, 2.5, 1, 0.75]
CASE_B = [20, 2.5, 1, 0.75]
CASE_C = [20, 2.5, 1, 0.3]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
