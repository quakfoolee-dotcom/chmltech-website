# FLD06 · Bubbling beds and two-phase exchange
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(U, db, Umf, H):
    if not (0.16 <= U <= 0.55):
        raise ValueError('Superficial speed (m/s) must be in [0.16, 0.55]')
    if not (15.0 <= db <= 140.0):
        raise ValueError('Bubble diameter (mm) must be in [15, 140]')
    if not (0.04 <= Umf <= 0.15):
        raise ValueError('Onset velocity (m/s) must be in [0.04, 0.15]')
    if not (0.5 <= H <= 3.0):
        raise ValueError('Dense height (m) must be in [0.5, 3]')
    q = U-Umf  # Excess flux (m/s)
    v = 0.711*sqrt(9.81*db/1000)  # Isolated rise scale (m/s)
    ub = q+v  # Bubble speed (m/s)
    t = H/ub  # Bubble flight time (s)
    delta = 100*q/ub  # Bubble holdup (%)
    return {
        'Excess flux (m/s)': q,
        'Isolated rise scale (m/s)': v,
        'Bubble speed (m/s)': ub,
        'Bubble flight time (s)': t,
        'Bubble holdup (%)': delta,
    }

# U: Superficial speed (m/s) [0.16, 0.55]
# db: Bubble diameter (mm) [15, 140]
# Umf: Onset velocity (m/s) [0.04, 0.15]
# H: Dense height (m) [0.5, 3]
cases = [
    [0.22, 60.0, 0.1, 1.5],
    [0.45, 60.0, 0.1, 1.5],
    [0.33, 35.0, 0.08, 1.1],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [2, 3, 3, 2, 2]
        limits = {4: 30}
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
