# FLD13 · Bubbling fluidized-bed reactor models
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(K, beta, t, k):
    if not (0.1 <= K <= 3.0):
        raise ValueError('Exchange coefficient (1/s) must be in [0.1, 3]')
    if not (0.1 <= beta <= 0.65):
        raise ValueError('Bubble feed share (–) must be in [0.1, 0.65]')
    if not (0.3 <= t <= 3.0):
        raise ValueError('Bubble transit time (s) must be in [0.3, 3]')
    if not (0.2 <= k <= 2.0):
        raise ValueError('Emulsion reaction rate (1/s) must be in [0.2, 2]')
    s = exp(-K*t)  # Untransferred fraction (–)
    b = beta*s  # Net bypass share (–)
    e = 1-exp(-k*3)  # Contacted conversion (–)
    X = 100*(1-b)*e  # Combined conversion (%)
    return {
        'Untransferred fraction (–)': s,
        'Net bypass share (–)': b,
        'Contacted conversion (–)': e,
        'Combined conversion (%)': X,
    }

# K: Exchange coefficient (1/s) [0.1, 3]
# beta: Bubble feed share (–) [0.1, 0.65]
# t: Bubble transit time (s) [0.3, 3]
# k: Emulsion reaction rate (1/s) [0.2, 2]
cases = [
    [0.4, 0.4, 1.5, 0.8],
    [1.8, 0.4, 1.5, 0.8],
    [1.2, 0.55, 1.0, 1.2],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [4, 4, 4, 2]
        limits = {3: 82}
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
