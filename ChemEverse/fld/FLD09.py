# FLD09 · Gas–particle heat transfer
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(d, v, rho, cp):
    if not (80.0 <= d <= 650.0):
        raise ValueError('Sphere size (µm) must be in [80, 650]')
    if not (0.2 <= v <= 3.0):
        raise ValueError('Slip speed (m/s) must be in [0.2, 3]')
    if not (1100.0 <= rho <= 3200.0):
        raise ValueError('Solid density (kg/m³) must be in [1100, 3200]')
    if not (500.0 <= cp <= 1200.0):
        raise ValueError('Heat capacity (J/kg/K) must be in [500, 1200]')
    D = d*1e-6  # Particle diameter (m)
    Re = 1.1*v*D/2e-5  # Slip Reynolds number (–)
    Nu = 2+0.6*sqrt(Re)*0.71**(1/3)  # Nusselt number (–)
    h = Nu*0.029/D  # Film coefficient (W/m²/K)
    tau = rho*cp*D/(6*h)  # Lumped time constant (s)
    t90 = log(10)*tau  # Time to 90% response (s)
    return {
        'Particle diameter (m)': D,
        'Slip Reynolds number (–)': Re,
        'Nusselt number (–)': Nu,
        'Film coefficient (W/m²/K)': h,
        'Lumped time constant (s)': tau,
        'Time to 90% response (s)': t90,
    }

# d: Sphere size (µm) [80, 650]
# v: Slip speed (m/s) [0.2, 3]
# rho: Solid density (kg/m³) [1100, 3200]
# cp: Heat capacity (J/kg/K) [500, 1200]
cases = [
    [180.0, 1.5, 2400.0, 800.0],
    [480.0, 1.5, 2400.0, 800.0],
    [350.0, 1.0, 2700.0, 900.0],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [6, 2, 3, 1, 4, 3]
        limits = {5: 0.5}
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
