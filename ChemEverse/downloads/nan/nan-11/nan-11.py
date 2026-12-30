# NAN11 · Nanomaterial washing and membrane diafiltration
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(c0, rej, dv, vol):
    if not 1 <= c0 <= 20:
        raise ValueError('Initial impurity (g/L) must be in [1, 20]')
    if not 0 <= rej <= 0.85:
        raise ValueError('Observed rejection (1) must be in [0, 0.85]')
    if not 0 <= dv <= 12:
        raise ValueError('Wash (diavolumes) must be in [0, 12]')
    if not 5 <= vol <= 300:
        raise ValueError('Retentate liquid volume (L) must be in [5, 300]')
    sieve = 1-rej  # Sieving (1)
    remain = c0*exp(-sieve*dv)  # Remaining concentration (g/L)
    mass = vol*remain  # Remaining impurity (g)
    removed = vol*(c0-remain)  # Removed impurity (g)
    wash = dv*vol  # Clean wash (L)
    clearance = 100*(1-remain/c0)  # Clearance (%)
    return {
        'Sieving (1)': sieve,
        'Remaining concentration (g/L)': remain,
        'Remaining impurity (g)': mass,
        'Removed impurity (g)': removed,
        'Clean wash (L)': wash,
        'Clearance (%)': clearance,
    }

def model(c0, rej, dv, vol):
    # Ordered outputs for numerical sweeps
    return tuple(solve(c0, rej, dv, vol).values())

# c0: Initial impurity (g/L) [1, 20]
# rej: Observed rejection (1) [0, 0.85]
# dv: Wash (diavolumes) [0, 12]
# vol: Retentate liquid volume (L) [5, 300]
CASE_A = [8, 0.15, 5, 100]
CASE_B = [8, 0.45, 5, 100]
CASE_C = [8, 0.15, 8, 100]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
