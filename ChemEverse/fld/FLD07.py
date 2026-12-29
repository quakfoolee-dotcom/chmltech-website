# FLD07 · Confinement, slugging and pressure fluctuations
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(db, D, lag, dz):
    if not (40.0 <= db <= 240.0):
        raise ValueError('Void diameter (mm) must be in [40, 240]')
    if not (250.0 <= D <= 650.0):
        raise ValueError('Column bore (mm) must be in [250, 650]')
    if not (80.0 <= lag <= 500.0):
        raise ValueError('Tap delay (ms) must be in [80, 500]')
    if not (80.0 <= dz <= 350.0):
        raise ValueError('Tap separation (mm) must be in [80, 350]')
    v = dz/lag  # Propagation speed (m/s)
    duration = db/1000/v  # Passage scale (s)
    f = 1/(2*duration)  # Illustrative passage frequency (Hz)
    ratio = db/D  # Confinement ratio (–)
    return {
        'Propagation speed (m/s)': v,
        'Passage scale (s)': duration,
        'Illustrative passage frequency (Hz)': f,
        'Confinement ratio (–)': ratio,
    }

# db: Void diameter (mm) [40, 240]
# D: Column bore (mm) [250, 650]
# lag: Tap delay (ms) [80, 500]
# dz: Tap separation (mm) [80, 350]
cases = [
    [90.0, 300.0, 200.0, 180.0],
    [200.0, 300.0, 200.0, 180.0],
    [160.0, 400.0, 250.0, 250.0],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [2, 3, 2, 3]
        limits = {3: 0.5}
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
