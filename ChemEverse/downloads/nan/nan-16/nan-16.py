# NAN16 · Structure–property relationships and composite thermal transport
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(phi, rad, ri, kf):
    if not 0.01 <= phi <= 0.2:
        raise ValueError('Filler volume fraction (dimensionless) must be in [0.01, 0.2]')
    if not 10 <= rad <= 300:
        raise ValueError('Particle radius (nm) must be in [10, 300]')
    if not 0 <= ri <= 100:
        raise ValueError('Boundary resistance (10⁻⁸ m² K/W) must be in [0, 100]')
    if not 1 <= kf <= 50:
        raise ValueError('Intrinsic filler conductivity (W/m K) must be in [1, 50]')
    kr = ri*1e-8*kf/(rad*1e-9)  # Boundary-to-filler resistance ratio (dimensionless)
    ka = kf/(1+kr)  # Apparent filler conductivity (W/m K)
    b = (ka-.2)/(ka+.4)  # Thermal contrast factor (dimensionless)
    ke = .2*(1+2*phi*b)/(1-phi*b)  # Effective conductivity (W/m K)
    gain = 100*(ke/.2-1)  # Conductivity change (%)
    return {
        'Boundary-to-filler resistance ratio (dimensionless)': kr,
        'Apparent filler conductivity (W/m K)': ka,
        'Thermal contrast factor (dimensionless)': b,
        'Effective conductivity (W/m K)': ke,
        'Conductivity change (%)': gain,
    }

def model(phi, rad, ri, kf):
    # Ordered outputs for numerical sweeps
    return tuple(solve(phi, rad, ri, kf).values())

# phi: Filler volume fraction (dimensionless) [0.01, 0.2]
# rad: Particle radius (nm) [10, 300]
# ri: Boundary resistance (10⁻⁸ m² K/W) [0, 100]
# kf: Intrinsic filler conductivity (W/m K) [1, 50]
CASE_A = [0.1, 50, 2, 10]
CASE_B = [0.1, 10, 8, 10]
CASE_C = [0.1, 50, 24.5, 10]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
