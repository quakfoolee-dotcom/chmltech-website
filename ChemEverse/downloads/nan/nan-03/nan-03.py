# NAN03 · Nucleation and nanoparticle growth
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(S, gamma, vm, T):
    if not 1.1 <= S <= 4:
        raise ValueError('Supersaturation (activity ratio) must be in [1.1, 4]')
    if not 0.02 <= gamma <= 0.11:
        raise ValueError('Interfacial free energy (J/m²) must be in [0.02, 0.11]')
    if not 10 <= vm <= 50:
        raise ValueError('Molar volume (cm³/mol) must be in [10, 50]')
    if not 290 <= T <= 400:
        raise ValueError('Temperature (K) must be in [290, 400]')
    gv = 8.314*T*log(S)/(vm*1e-6)  # Positive bulk driving force (J/m³)
    rc = 2*gamma/gv*1e9  # Critical embryo radius (nm)
    G = 16*pi*gamma**3/(3*gv**2)  # Barrier (J per embryo)
    bar = G/(1.380649e-23*T)  # Barrier (thermal energy units)
    rate = -bar/log(10)  # Log normalized rate (base 10)
    return {
        'Positive bulk driving force (J/m³)': gv,
        'Critical embryo radius (nm)': rc,
        'Barrier (J per embryo)': G,
        'Barrier (thermal energy units)': bar,
        'Log normalized rate (base 10)': rate,
    }

def model(S, gamma, vm, T):
    # Ordered outputs for numerical sweeps
    return tuple(solve(S, gamma, vm, T).values())

# S: Supersaturation (activity ratio) [1.1, 4]
# gamma: Interfacial free energy (J/m²) [0.02, 0.11]
# vm: Molar volume (cm³/mol) [10, 50]
# T: Temperature (K) [290, 400]
CASE_A = [1.6, 0.045, 32, 320]
CASE_B = [2.2, 0.045, 32, 320]
CASE_C = [2.2, 0.075, 32, 320]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
