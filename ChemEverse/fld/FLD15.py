# FLD15 · Gas–solid reaction fronts and shrinking cores
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(X, td, tf, tr):
    if not (0.1 <= X <= 0.99):
        raise ValueError('Target conversion (–) must be in [0.1, 0.99]')
    if not (40.0 <= td <= 500.0):
        raise ValueError('Diffusion time scale (s) must be in [40, 500]')
    if not (10.0 <= tf <= 100.0):
        raise ValueError('Film time scale (s) must be in [10, 100]')
    if not (20.0 <= tr <= 200.0):
        raise ValueError('Reaction time scale (s) must be in [20, 200]')
    z = (1-X)**(1/3)  # Core radius ratio (–)
    film = tf*X  # External film time (s)
    ash = td*(1-3*z*z+2*z**3)  # Product-layer time (s)
    chem = tr*(1-z)  # Interface time (s)
    t = film+ash+chem  # Conversion time (s)
    return {
        'Core radius ratio (–)': z,
        'External film time (s)': film,
        'Product-layer time (s)': ash,
        'Interface time (s)': chem,
        'Conversion time (s)': t,
    }

# X: Target conversion (–) [0.1, 0.99]
# td: Diffusion time scale (s) [40, 500]
# tf: Film time scale (s) [10, 100]
# tr: Reaction time scale (s) [20, 200]
cases = [
    [0.6, 220.0, 40.0, 100.0],
    [0.95, 220.0, 40.0, 100.0],
    [0.85, 360.0, 55.0, 120.0],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [4, 2, 2, 2, 2]
        limits = {4: 160}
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
