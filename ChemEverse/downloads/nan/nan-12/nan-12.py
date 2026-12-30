# NAN12 · Drying nanomaterials without losing structure
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(dry, wi, wf, eff):
    if not 1 <= dry <= 100:
        raise ValueError('Dry solid mass (kg) must be in [1, 100]')
    if not 0.2 <= wi <= 0.95:
        raise ValueError('Initial moisture, wet basis (1) must be in [0.2, 0.95]')
    if not 0.005 <= wf <= 0.15:
        raise ValueError('Final moisture, wet basis (1) must be in [0.005, 0.15]')
    if not 0.2 <= eff <= 0.9:
        raise ValueError('Apparent latent energy fraction (1) must be in [0.2, 0.9]')
    winit = dry*wi/(1-wi)  # Initial water (kg)
    wfinal = dry*wf/(1-wf)  # Final water (kg)
    evap = winit-wfinal  # Water removed (kg)
    latent = 2.4*evap  # Latent load (MJ)
    energy = latent/eff  # Supplied energy (MJ)
    spec = energy/dry  # Specific supplied energy (MJ/kg dry)
    return {
        'Initial water (kg)': winit,
        'Final water (kg)': wfinal,
        'Water removed (kg)': evap,
        'Latent load (MJ)': latent,
        'Supplied energy (MJ)': energy,
        'Specific supplied energy (MJ/kg dry)': spec,
    }

def model(dry, wi, wf, eff):
    # Ordered outputs for numerical sweeps
    return tuple(solve(dry, wi, wf, eff).values())

# dry: Dry solid mass (kg) [1, 100]
# wi: Initial moisture, wet basis (1) [0.2, 0.95]
# wf: Final moisture, wet basis (1) [0.005, 0.15]
# eff: Apparent latent energy fraction (1) [0.2, 0.9]
CASE_A = [10, 0.8, 0.05, 0.5]
CASE_B = [10, 0.6, 0.05, 0.65]
CASE_C = [10, 0.8, 0.05, 0.8]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
