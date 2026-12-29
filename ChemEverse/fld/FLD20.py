# FLD20 · Capstone · a circulating mineral heater
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(F, eta, G, U):
    if not (0.4 <= F <= 3.0):
        raise ValueError('Fresh solids (kg/s) must be in [0.4, 3]')
    if not (96.0 <= eta <= 99.9):
        raise ValueError('Cyclone recovery (%) must be in [96, 99.9]')
    if not (12.0 <= G <= 60.0):
        raise ValueError('Riser solids flux (kg/m²/s) must be in [12, 60]')
    if not (3.0 <= U <= 7.0):
        raise ValueError('Riser gas speed (m/s) must be in [3, 7]')
    R = 9*F  # Target return (kg/s)
    A = (F+R)/G  # Riser area (m²)
    D = sqrt(4*A/pi)  # Riser bore (m)
    V = A*U  # Gas volume rate (m³/s)
    loss = (F+R)*(1-eta/100)  # Unrecovered solids (kg/s)
    prod = F-loss  # Net product (kg/s)
    Q = (F*0.85+V*1.02)*90  # Delivered heat (kW)
    fan = V*14/0.7  # Blower electricity (kW)
    P = Q/0.9+fan  # Total electricity (kW)
    I = P/(3.6*prod)  # Specific electricity (kWh/t)
    return {
        'Target return (kg/s)': R,
        'Riser area (m²)': A,
        'Riser bore (m)': D,
        'Gas volume rate (m³/s)': V,
        'Unrecovered solids (kg/s)': loss,
        'Net product (kg/s)': prod,
        'Delivered heat (kW)': Q,
        'Blower electricity (kW)': fan,
        'Total electricity (kW)': P,
        'Specific electricity (kWh/t)': I,
    }

# F: Fresh solids (kg/s) [0.4, 3]
# eta: Cyclone recovery (%) [96, 99.9]
# G: Riser solids flux (kg/m²/s) [12, 60]
# U: Riser gas speed (m/s) [3, 7]
cases = [
    [1.0, 99.0, 30.0, 5.0],
    [2.2, 99.0, 30.0, 5.0],
    [1.6, 98.5, 24.0, 5.5],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [2, 4, 4, 3, 3, 3, 2, 2, 2, 2]
        limits = {9: 95, 4: 0.12, 5: 0.8611111111111112, 8: 600}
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
