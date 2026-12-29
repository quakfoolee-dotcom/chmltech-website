# FLD16 · Reactor heat management and thermal feedback
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(Q, UA, F, T):
    if not (60.0 <= Q <= 300.0):
        raise ValueError('Released power (kW) must be in [60, 300]')
    if not (0.5 <= UA <= 5.0):
        raise ValueError('Coil conductance (kW/K) must be in [0.5, 5]')
    if not (0.4 <= F <= 2.0):
        raise ValueError('Feed capacity rate (kW/K) must be in [0.4, 2]')
    if not (55.0 <= T <= 95.0):
        raise ValueError('Target bed temperature (°C) must be in [55, 95]')
    sensible = F*(T-25)  # Feed heating (kW)
    coil = UA*(T-30)  # Coil removal (kW)
    required = Q-sensible  # Required coil duty (kW)
    margin = coil-required  # Available duty margin (kW)
    return {
        'Feed heating (kW)': sensible,
        'Coil removal (kW)': coil,
        'Required coil duty (kW)': required,
        'Available duty margin (kW)': margin,
    }

# Q: Released power (kW) [60, 300]
# UA: Coil conductance (kW/K) [0.5, 5]
# F: Feed capacity rate (kW/K) [0.4, 2]
# T: Target bed temperature (°C) [55, 95]
cases = [
    [140.0, 2.0, 1.0, 80.0],
    [230.0, 2.0, 1.0, 80.0],
    [200.0, 2.5, 1.3, 70.0],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [2, 2, 2, 2]
        limits = {3: 10, 2: 0}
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
