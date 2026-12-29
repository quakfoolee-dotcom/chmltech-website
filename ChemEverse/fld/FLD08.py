# FLD08 · Turbulent and fast fluidization
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(G, v, rho, L):
    if not (15.0 <= G <= 160.0):
        raise ValueError('Solids flux (kg/m²/s) must be in [15, 160]')
    if not (1.0 <= v <= 6.0):
        raise ValueError('Net solids speed (m/s) must be in [1, 6]')
    if not (1200.0 <= rho <= 3600.0):
        raise ValueError('Particle density (kg/m³) must be in [1200, 3600]')
    if not (2.0 <= L <= 15.0):
        raise ValueError('Tap spacing (m) must be in [2, 15]')
    c = G/v  # Suspension loading (kg/m³)
    alpha = c/rho  # Solids holdup (–)
    grad = alpha*(rho-1.2)*9.81  # Solids gradient (Pa/m)
    dp = grad*L/1000  # Solids head (kPa)
    return {
        'Suspension loading (kg/m³)': c,
        'Solids holdup (–)': alpha,
        'Solids gradient (Pa/m)': grad,
        'Solids head (kPa)': dp,
    }

# G: Solids flux (kg/m²/s) [15, 160]
# v: Net solids speed (m/s) [1, 6]
# rho: Particle density (kg/m³) [1200, 3600]
# L: Tap spacing (m) [2, 15]
cases = [
    [45.0, 3.0, 2200.0, 10.0],
    [120.0, 3.0, 2200.0, 10.0],
    [90.0, 2.0, 1800.0, 8.0],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [1, 5, 1, 2]
        limits = {3: 3}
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
