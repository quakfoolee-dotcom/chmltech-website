# FLD10 · Film transfer and surface reaction
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(d, ks, v, C):
    if not (100.0 <= d <= 700.0):
        raise ValueError('Particle size (µm) must be in [100, 700]')
    if not (0.02 <= ks <= 0.8):
        raise ValueError('Surface rate coefficient (m/s) must be in [0.02, 0.8]')
    if not (0.2 <= v <= 3.0):
        raise ValueError('Slip velocity (m/s) must be in [0.2, 3]')
    if not (0.1 <= C <= 2.0):
        raise ValueError('Bulk concentration (mol/m³) must be in [0.1, 2]')
    D = d*1e-6  # Diameter (m)
    Re = v*D/1.5e-5  # Reynolds number (–)
    Sh = 2+0.6*sqrt(Re)*0.75**(1/3)  # Sherwood number (–)
    kg = Sh*2e-5/D  # Film velocity (m/s)
    Cs = kg*C/(kg+ks)  # Surface concentration (mol/m³)
    J = ks*Cs  # Consumption flux (mol/m²/s)
    return {
        'Diameter (m)': D,
        'Reynolds number (–)': Re,
        'Sherwood number (–)': Sh,
        'Film velocity (m/s)': kg,
        'Surface concentration (mol/m³)': Cs,
        'Consumption flux (mol/m²/s)': J,
    }

# d: Particle size (µm) [100, 700]
# ks: Surface rate coefficient (m/s) [0.02, 0.8]
# v: Slip velocity (m/s) [0.2, 3]
# C: Bulk concentration (mol/m³) [0.1, 2]
cases = [
    [180.0, 0.3, 1.0, 0.8],
    [550.0, 0.3, 1.0, 0.8],
    [400.0, 0.14, 1.5, 1.1],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [6, 2, 3, 3, 4, 4]
        limits = {5: 0.1}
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
