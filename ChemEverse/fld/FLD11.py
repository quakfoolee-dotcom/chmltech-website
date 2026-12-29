# FLD11 · Solids mixing and residence time distributions
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(tau, k, N, Q):
    if not (5.0 <= tau <= 65.0):
        raise ValueError('Mean residence time (s) must be in [5, 65]')
    if not (0.015 <= k <= 0.16):
        raise ValueError('First-order rate (1/s) must be in [0.015, 0.16]')
    if not (1.0 <= N <= 8.0 and int(N) == N):
        raise ValueError('Equal cells (count) must be in [1, 8] and integral')
    if not (1.0 <= Q <= 10.0):
        raise ValueError('Solids feed (kg/s) must be in [1, 10]')
    M = Q*tau  # Solids inventory (kg)
    sd = tau/sqrt(N)  # RTD standard deviation (s)
    Da = k*tau/N  # Stage Damköhler number (–)
    s = 1/(1+Da)  # Stage survival (–)
    X = 100*(1-s**N)  # Overall conversion (%)
    return {
        'Solids inventory (kg)': M,
        'RTD standard deviation (s)': sd,
        'Stage Damköhler number (–)': Da,
        'Stage survival (–)': s,
        'Overall conversion (%)': X,
    }

# tau: Mean residence time (s) [5, 65]
# k: First-order rate (1/s) [0.015, 0.16]
# N: Equal cells (count) [1, 8]
# Q: Solids feed (kg/s) [1, 10]
cases = [
    [15.0, 0.06, 3.0, 4.0],
    [40.0, 0.06, 3.0, 4.0],
    [28.0, 0.1, 6.0, 5.0],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [1, 2, 2, 4, 2]
        limits = {4: 80}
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
