# NAN02 · Surface energy and thermodynamic stability
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(r, gamma, vm, T):
    if not 2 <= r <= 80:
        raise ValueError('Particle radius (nm) must be in [2, 80]')
    if not 0.02 <= gamma <= 0.2:
        raise ValueError('Interfacial free energy (J/m²) must be in [0.02, 0.2]')
    if not 8 <= vm <= 50:
        raise ValueError('Molar volume (cm³/mol) must be in [8, 50]')
    if not 280 <= T <= 360:
        raise ValueError('Temperature (K) must be in [280, 360]')
    cap = 2*gamma*vm*1000/r  # Capillarity energy scale (J/mol)
    theta = cap/(8.314*T)  # Curvature exponent (dimensionless)
    ratio = exp(theta)  # Curved to bulk solubility (ratio)
    pc = 2*gamma*1000/r  # Capillary stress scale (MPa)
    return {
        'Capillarity energy scale (J/mol)': cap,
        'Curvature exponent (dimensionless)': theta,
        'Curved to bulk solubility (ratio)': ratio,
        'Capillary stress scale (MPa)': pc,
    }

def model(r, gamma, vm, T):
    # Ordered outputs for numerical sweeps
    return tuple(solve(r, gamma, vm, T).values())

# r: Particle radius (nm) [2, 80]
# gamma: Interfacial free energy (J/m²) [0.02, 0.2]
# vm: Molar volume (cm³/mol) [8, 50]
# T: Temperature (K) [280, 360]
CASE_A = [10, 0.1, 25, 300]
CASE_B = [4, 0.1, 25, 300]
CASE_C = [4, 0.04, 25, 300]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
