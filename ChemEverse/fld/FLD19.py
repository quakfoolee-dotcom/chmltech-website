# FLD19 · Dynamic similarity and scale-up
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(d, mu, rho, Re):
    if not (100.0 <= d <= 800.0):
        raise ValueError('Reference diameter (µm) must be in [100, 800]')
    if not (14.0 <= mu <= 32.0):
        raise ValueError('Surrogate viscosity (µPa s) must be in [14, 32]')
    if not (0.7 <= rho <= 3.0):
        raise ValueError('Surrogate gas density (kg/m³) must be in [0.7, 3]')
    if not (5.0 <= Re <= 60.0):
        raise ValueError('Reference particle Re (–) must be in [5, 60]')
    Ar = 9.81*(d*1e-6)**3*1.2*(2500-1.2)/(18e-6)**2  # Reference Archimedes number (–)
    D = (Ar*(mu*1e-6)**2/(9.81*rho*(1600-rho)))**(1/3)  # Required surrogate size (m)
    Uref = Re*18/(1.2*d)  # Reference gas speed (m/s)
    U = Re*mu*1e-6/(rho*D)  # Surrogate gas speed (m/s)
    return {
        'Reference Archimedes number (–)': Ar,
        'Required surrogate size (m)': D,
        'Reference gas speed (m/s)': Uref,
        'Surrogate gas speed (m/s)': U,
    }

# d: Reference diameter (µm) [100, 800]
# mu: Surrogate viscosity (µPa s) [14, 32]
# rho: Surrogate gas density (kg/m³) [0.7, 3]
# Re: Reference particle Re (–) [5, 60]
cases = [
    [300.0, 22.0, 1.4, 30.0],
    [600.0, 22.0, 1.4, 30.0],
    [500.0, 28.0, 2.0, 45.0],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [1, 6, 3, 3]
        limits = {3: 1}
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
