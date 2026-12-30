# NAN20 · Integrated nanomaterial manufacturing design studio
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(dr, ew, wc, eh):
    if not 0.5 <= dr <= 5:
        raise ValueError('Wash ratio D (1) must be in [0.5, 5]')
    if not 0.6 <= ew <= 1:
        raise ValueError('Wash contact factor (1) must be in [0.6, 1]')
    if not 1 <= wc <= 5:
        raise ValueError('Cake water/clean solids (kg/kg) must be in [1, 5]')
    if not 0.4 <= eh <= 0.9:
        raise ValueError('Thermal efficiency (1) must be in [0.4, 0.9]')
    ms = 20*0.98  # Clean material retained (kg)
    water = 100*dr  # Additional wash water (kg)
    imp = exp(-ew*dr)  # Residual dry impurity (kg)
    ppm = 1000000*imp/(ms+imp)  # Dry-basis impurity (ppm)
    evap = ms*(wc-0.05)  # Water evaporated (kg)
    energy = 2.26*evap/eh  # Delivered latent-energy estimate (MJ)
    margin = min((500-water)/500,(2000-ppm)/2000,(300-energy)/300)  # Minimum normalized margin (1)
    return {
        'Clean material retained (kg)': ms,
        'Additional wash water (kg)': water,
        'Residual dry impurity (kg)': imp,
        'Dry-basis impurity (ppm)': ppm,
        'Water evaporated (kg)': evap,
        'Delivered latent-energy estimate (MJ)': energy,
        'Minimum normalized margin (1)': margin,
    }

def model(dr, ew, wc, eh):
    # Ordered outputs for numerical sweeps
    return tuple(solve(dr, ew, wc, eh).values())

# dr: Wash ratio D (1) [0.5, 5]
# ew: Wash contact factor (1) [0.6, 1]
# wc: Cake water/clean solids (kg/kg) [1, 5]
# eh: Thermal efficiency (1) [0.4, 0.9]
CASE_A = [4, 0.9, 2, 0.65]
CASE_B = [2.5, 0.9, 4, 0.55]
CASE_C = [5, 0.6, 1.5, 0.7]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
