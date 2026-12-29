# FLD05 · Homogeneous fluidization and bed expansion
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(U, ut, n, Hs):
    if not (4.0 <= U <= 35.0):
        raise ValueError('Superficial speed (mm/s) must be in [4, 35]')
    if not (45.0 <= ut <= 95.0):
        raise ValueError('Terminal speed (mm/s) must be in [45, 95]')
    if not (3.6 <= n <= 5.2):
        raise ValueError('Richardson–Zaki exponent (–) must be in [3.6, 5.2]')
    if not (0.08 <= Hs <= 0.35):
        raise ValueError('Solid volume per area (m) must be in [0.08, 0.35]')
    r = U/ut  # Reduced velocity (–)
    eps = r**(1/n)  # Expanded voidage (–)
    alpha = 1-eps  # Solids fraction (–)
    H = Hs/alpha  # Expanded bed height (m)
    return {
        'Reduced velocity (–)': r,
        'Expanded voidage (–)': eps,
        'Solids fraction (–)': alpha,
        'Expanded bed height (m)': H,
    }

# U: Superficial speed (mm/s) [4, 35]
# ut: Terminal speed (mm/s) [45, 95]
# n: Richardson–Zaki exponent (–) [3.6, 5.2]
# Hs: Solid volume per area (m) [0.08, 0.35]
cases = [
    [8.0, 65.0, 4.5, 0.18],
    [25.0, 65.0, 4.5, 0.18],
    [18.0, 55.0, 4.0, 0.24],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [4, 4, 4, 3]
        limits = {3: 0.8}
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
