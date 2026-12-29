# FLD02 · Particle size, shape and Geldart behaviour
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(x, df, dc, phi):
    if not (0.02 <= x <= 0.6):
        raise ValueError('Fine volume fraction (–) must be in [0.02, 0.6]')
    if not (40.0 <= df <= 140.0):
        raise ValueError('Fine diameter (µm) must be in [40, 140]')
    if not (200.0 <= dc <= 700.0):
        raise ValueError('Coarse diameter (µm) must be in [200, 700]')
    if not (0.5 <= phi <= 1.0):
        raise ValueError('Common sphericity (–) must be in [0.5, 1]')
    sf = x/df  # Fine area term (µm⁻¹)
    sc = (1-x)/dc  # Coarse area term (µm⁻¹)
    d32 = 1/(sf+sc)  # Sauter diameter (µm)
    area = 6e6/(phi*d32)  # External area (m²/m³ solid)
    return {
        'Fine area term (µm⁻¹)': sf,
        'Coarse area term (µm⁻¹)': sc,
        'Sauter diameter (µm)': d32,
        'External area (m²/m³ solid)': area,
    }

# x: Fine volume fraction (–) [0.02, 0.6]
# df: Fine diameter (µm) [40, 140]
# dc: Coarse diameter (µm) [200, 700]
# phi: Common sphericity (–) [0.5, 1]
cases = [
    [0.12, 70.0, 400.0, 0.9],
    [0.35, 70.0, 400.0, 0.9],
    [0.25, 50.0, 550.0, 0.72],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [6, 6, 1, 0]
        limits = {3: 35000}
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
