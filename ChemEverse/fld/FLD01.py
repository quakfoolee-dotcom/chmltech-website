# FLD01 · Solids inventory and buoyant bed weight
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(M, A, rho, eps):
    if not (20.0 <= M <= 180.0):
        raise ValueError('Dry inventory (kg) must be in [20, 180]')
    if not (0.08 <= A <= 0.4):
        raise ValueError('Column area (m²) must be in [0.08, 0.4]')
    if not (900.0 <= rho <= 4000.0):
        raise ValueError('Particle density (kg/m³) must be in [900, 4000]')
    if not (0.35 <= eps <= 0.8):
        raise ValueError('Bed voidage (–) must be in [0.35, 0.8]')
    V = M/rho  # Solid volume (m³)
    H = V/(A*(1-eps))  # Expanded height (m)
    W = M*9.81*(1-1.2/rho)  # Effective weight (N)
    dp = W/A/1000  # Bed pressure drop (kPa)
    return {
        'Solid volume (m³)': V,
        'Expanded height (m)': H,
        'Effective weight (N)': W,
        'Bed pressure drop (kPa)': dp,
    }

# M: Dry inventory (kg) [20, 180]
# A: Column area (m²) [0.08, 0.4]
# rho: Particle density (kg/m³) [900, 4000]
# eps: Bed voidage (–) [0.35, 0.8]
cases = [
    [80.0, 0.2, 2500.0, 0.45],
    [140.0, 0.2, 2500.0, 0.45],
    [110.0, 0.12, 2000.0, 0.62],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [3, 3, 1, 2]
        limits = {3: 5}
        results = solve(*values)
        for index, ((title, result), digits) in enumerate(zip(results.items(), places)):
            if abs(result) < 1e-12:
                result = 0.0
            if digits == 0 and abs(result) < 1000 and abs(result - round(result)) > 1e-10:
                digits = 2
            if digits >= 6 or 0 < abs(result) < 10**(-digits):
                shown = f'{result:.3e}'
            else:
                shown = f'{result:,.{digits}f}'
            limit = limits.get(index)
            if limit is not None and abs(result - limit) > 1e-10:
                # A rounded result must stay on the same side of each design limit.
                for significant in range(4, 18):
                    if (float(shown.replace(',', '')) - limit) * (result - limit) > 0:
                        break
                    shown = f'{result:.{significant}g}'
            print(f'{title} = {shown}')
