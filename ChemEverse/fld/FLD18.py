# FLD18 · Cold-flow validation and model discrepancy
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(p, y, u, v):
    if not (1650.0 <= p <= 2400.0):
        raise ValueError('Predicted drop (Pa) must be in [1650, 2400]')
    if not (1750.0 <= y <= 2250.0):
        raise ValueError('Observed drop (Pa) must be in [1750, 2250]')
    if not (10.0 <= u <= 100.0):
        raise ValueError('Measurement uncertainty (Pa) must be in [10, 100]')
    if not (15.0 <= v <= 130.0):
        raise ValueError('Prediction uncertainty (Pa) must be in [15, 130]')
    err = p-y  # Signed discrepancy (Pa)
    variance = u**2+v**2  # Comparison variance (Pa²)
    uc = sqrt(variance)  # Combined uncertainty (Pa)
    z = abs(err)/uc  # Standardized discrepancy (–)
    return {
        'Signed discrepancy (Pa)': err,
        'Comparison variance (Pa²)': variance,
        'Combined uncertainty (Pa)': uc,
        'Standardized discrepancy (–)': z,
    }

# p: Predicted drop (Pa) [1650, 2400]
# y: Observed drop (Pa) [1750, 2250]
# u: Measurement uncertainty (Pa) [10, 100]
# v: Prediction uncertainty (Pa) [15, 130]
cases = [
    [2050.0, 2000.0, 45.0, 60.0],
    [2250.0, 2000.0, 45.0, 60.0],
    [1850.0, 2060.0, 70.0, 55.0],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [1, 0, 1, 3]
        limits = {3: 1.96}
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
