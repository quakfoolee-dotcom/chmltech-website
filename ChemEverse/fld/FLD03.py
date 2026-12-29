# FLD03 · Single-particle drag and terminal settling
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(d, rho, gas, mu):
    if not (40.0 <= d <= 400.0):
        raise ValueError('Sphere diameter (µm) must be in [40, 400]')
    if not (800.0 <= rho <= 3200.0):
        raise ValueError('Solid density (kg/m³) must be in [800, 3200]')
    if not (0.8 <= gas <= 2.0):
        raise ValueError('Gas density (kg/m³) must be in [0.8, 2]')
    if not (15.0 <= mu <= 32.0):
        raise ValueError('Viscosity (µPa s) must be in [15, 32]')
    Ar = 9.81*(d*1e-6)**3*gas*(rho-gas)/(mu*1e-6)**2  # Archimedes number (–)
    R0 = Ar/18  # Stokes trial Re (–)
    R1 = R0-(R0+0.15*R0**1.687-R0)/(1+0.25305*R0**0.687)  # Newton step 1 (–)
    R2 = R1-(R1+0.15*R1**1.687-R0)/(1+0.25305*R1**0.687)  # Newton step 2 (–)
    R3 = R2-(R2+0.15*R2**1.687-R0)/(1+0.25305*R2**0.687)  # Newton step 3 (–)
    R4 = R3-(R3+0.15*R3**1.687-R0)/(1+0.25305*R3**0.687)  # Newton step 4 (–)
    R5 = R4-(R4+0.15*R4**1.687-R0)/(1+0.25305*R4**0.687)  # Newton step 5 (–)
    R6 = R5-(R5+0.15*R5**1.687-R0)/(1+0.25305*R5**0.687)  # Newton step 6 (–)
    R7 = R6-(R6+0.15*R6**1.687-R0)/(1+0.25305*R6**0.687)  # Newton step 7 (–)
    ut = R7*mu/(gas*d)  # Terminal speed (m/s)
    return {
        'Archimedes number (–)': Ar,
        'Stokes trial Re (–)': R0,
        'Newton step 1 (–)': R1,
        'Newton step 2 (–)': R2,
        'Newton step 3 (–)': R3,
        'Newton step 4 (–)': R4,
        'Newton step 5 (–)': R5,
        'Newton step 6 (–)': R6,
        'Newton step 7 (–)': R7,
        'Terminal speed (m/s)': ut,
    }

# d: Sphere diameter (µm) [40, 400]
# rho: Solid density (kg/m³) [800, 3200]
# gas: Gas density (kg/m³) [0.8, 2]
# mu: Viscosity (µPa s) [15, 32]
cases = [
    [120.0, 2000.0, 1.2, 18.0],
    [240.0, 2000.0, 1.2, 18.0],
    [320.0, 1400.0, 1.1, 22.0],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [2, 4, 4, 4, 4, 4, 4, 4, 4, 3]
        limits = {9: 1}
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
