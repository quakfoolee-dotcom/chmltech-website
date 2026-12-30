# NAN09 · Surface functionalization and ligand coverage
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(ct, site, aff, vol):
    if not 0.1 <= ct <= 15:
        raise ValueError('Total ligand concentration (mmol/L) must be in [0.1, 15]')
    if not 0.5 <= site <= 12:
        raise ValueError('Accessible site capacity (mmol/L) must be in [0.5, 12]')
    if not 0.05 <= aff <= 3:
        raise ValueError('Affinity K (L/mmol) must be in [0.05, 3]')
    if not 1 <= vol <= 30:
        raise ValueError('Liquid volume (L) must be in [1, 30]')
    bcoef = 1+aff*(site-ct)  # Quadratic coefficient b (dimensionless)
    free = 2*ct/(bcoef+sqrt(bcoef**2+4*aff*ct))  # Equilibrium free ligand (mmol/L)
    theta = aff*free/(1+aff*free)  # Occupied fraction (1)
    bound = site*theta  # Bound concentration (mmol/L)
    amount = vol*bound  # Adsorbed amount (mmol)
    use = 100*bound/ct  # Ligand utilization (%)
    return {
        'Quadratic coefficient b (dimensionless)': bcoef,
        'Equilibrium free ligand (mmol/L)': free,
        'Occupied fraction (1)': theta,
        'Bound concentration (mmol/L)': bound,
        'Adsorbed amount (mmol)': amount,
        'Ligand utilization (%)': use,
    }

def model(ct, site, aff, vol):
    # Ordered outputs for numerical sweeps
    return tuple(solve(ct, site, aff, vol).values())

# ct: Total ligand concentration (mmol/L) [0.1, 15]
# site: Accessible site capacity (mmol/L) [0.5, 12]
# aff: Affinity K (L/mmol) [0.05, 3]
# vol: Liquid volume (L) [1, 30]
CASE_A = [5, 6, 0.8, 10]
CASE_B = [10, 6, 0.8, 10]
CASE_C = [5, 12, 0.8, 10]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
