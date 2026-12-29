# FLD14 · Circulating beds and loop pressure balance
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(H, eps, rho, loss):
    if not (1.0 <= H <= 6.0):
        raise ValueError('Standpipe fill (m) must be in [1, 6]')
    if not (0.38 <= eps <= 0.65):
        raise ValueError('Standpipe voidage (–) must be in [0.38, 0.65]')
    if not (1000.0 <= rho <= 3000.0):
        raise ValueError('Solid density (kg/m³) must be in [1000, 3000]')
    if not (4.0 <= loss <= 28.0):
        raise ValueError('Other loop losses (kPa) must be in [4, 28]')
    bulk = (rho-1.2)*(1-eps)  # Buoyant bulk density (kg/m³)
    head = bulk*9.81*H/1000  # Return head (kPa)
    need = loss+9  # Required head (kPa)
    margin = head-need  # Head margin (kPa)
    return {
        'Buoyant bulk density (kg/m³)': bulk,
        'Return head (kPa)': head,
        'Required head (kPa)': need,
        'Head margin (kPa)': margin,
    }

# H: Standpipe fill (m) [1, 6]
# eps: Standpipe voidage (–) [0.38, 0.65]
# rho: Solid density (kg/m³) [1000, 3000]
# loss: Other loop losses (kPa) [4, 28]
cases = [
    [4.0, 0.48, 1800.0, 16.0],
    [2.5, 0.48, 1800.0, 16.0],
    [3.8, 0.57, 1500.0, 19.0],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [1, 2, 2, 2]
        limits = {3: 3}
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
