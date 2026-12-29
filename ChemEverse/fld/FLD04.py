# FLD04 · Packed-bed resistance and incipient fluidization
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(d, eps, rho, phi):
    if not (100.0 <= d <= 850.0):
        raise ValueError('Volume diameter (µm) must be in [100, 850]')
    if not (0.36 <= eps <= 0.54):
        raise ValueError('Onset voidage (–) must be in [0.36, 0.54]')
    if not (900.0 <= rho <= 3600.0):
        raise ValueError('Particle density (kg/m³) must be in [900, 3600]')
    if not (0.55 <= phi <= 1.0):
        raise ValueError('Sphericity (–) must be in [0.55, 1]')
    D = phi*d*1e-6  # Drag diameter (m)
    a = 150*1.8e-5*(1-eps)**2/(eps**3*D**2)  # Viscous coefficient (Pa s/m²)
    b = 1.75*1.2*(1-eps)/(eps**3*D)  # Inertial coefficient (kg/m⁴)
    w = (rho-1.2)*9.81*(1-eps)  # Load gradient (Pa/m)
    Umf = 2*w/(a+sqrt(a*a+4*b*w))  # Minimum fluidization velocity (m/s)
    return {
        'Drag diameter (m)': D,
        'Viscous coefficient (Pa s/m²)': a,
        'Inertial coefficient (kg/m⁴)': b,
        'Load gradient (Pa/m)': w,
        'Minimum fluidization velocity (m/s)': Umf,
    }

# d: Volume diameter (µm) [100, 850]
# eps: Onset voidage (–) [0.36, 0.54]
# rho: Particle density (kg/m³) [900, 3600]
# phi: Sphericity (–) [0.55, 1]
cases = [
    [300.0, 0.42, 2500.0, 0.9],
    [650.0, 0.42, 2500.0, 0.9],
    [500.0, 0.47, 1900.0, 0.75],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [6, 0, 0, 0, 4]
        limits = {4: 0.2}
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
