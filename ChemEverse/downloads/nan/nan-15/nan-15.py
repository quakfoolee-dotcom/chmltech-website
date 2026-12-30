# NAN15 · Gas adsorption, BET area and pore architecture
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(s, i, vp):
    if not 0.006 <= s <= 0.06:
        raise ValueError('BET slope (g/std cm³) must be in [0.006, 0.06]')
    if not 0.0005 <= i <= 0.01:
        raise ValueError('BET intercept (g/std cm³) must be in [0.0005, 0.01]')
    if not 0.1 <= vp <= 1:
        raise ValueError('Accessible pore volume (cm³/g) must be in [0.1, 1]')
    vm = 1/(s+i)  # Monolayer uptake (std cm³/g)
    bc = 1+s/i  # BET constant (dimensionless)
    area = vm*6.02214076e23*0.162e-18/22414  # Specific area (m²/g)
    dh = 4000*vp/area  # Equivalent cylindrical diameter (nm)
    return {
        'Monolayer uptake (std cm³/g)': vm,
        'BET constant (dimensionless)': bc,
        'Specific area (m²/g)': area,
        'Equivalent cylindrical diameter (nm)': dh,
    }

def model(s, i, vp):
    # Ordered outputs for numerical sweeps
    return tuple(solve(s, i, vp).values())

# s: BET slope (g/std cm³) [0.006, 0.06]
# i: BET intercept (g/std cm³) [0.0005, 0.01]
# vp: Accessible pore volume (cm³/g) [0.1, 1]
CASE_A = [0.018, 0.002, 0.4]
CASE_B = [0.034, 0.006, 0.7]
CASE_C = [0.014, 0.006, 0.8]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
