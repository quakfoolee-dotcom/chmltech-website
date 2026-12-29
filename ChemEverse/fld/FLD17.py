# FLD17 · Eulerian CFD and grid convergence
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(e, b, pf, r):
    if not (2.0 <= e <= 100.0):
        raise ValueError('Medium minus fine (Pa) must be in [2, 100]')
    if not (1.4 <= b <= 5.0):
        raise ValueError('Ratio of successive differences (–) must be in [1.4, 5]')
    if not (800.0 <= pf <= 4000.0):
        raise ValueError('Fine-grid pressure difference (Pa) must be in [800, 4000]')
    if not (1.35 <= r <= 2.0):
        raise ValueError('Grid refinement ratio (–) must be in [1.35, 2]')
    mid = pf+e  # Medium grid (Pa)
    coarse = mid+b*e  # Coarse grid (Pa)
    order = log((coarse-mid)/(mid-pf))/log(r)  # Observed order (–)
    ext = pf-e/(r**order-1)  # Extrapolated pressure (Pa)
    gci = 125*abs(pf-ext)/pf  # Fine-grid GCI (%)
    return {
        'Medium grid (Pa)': mid,
        'Coarse grid (Pa)': coarse,
        'Observed order (–)': order,
        'Extrapolated pressure (Pa)': ext,
        'Fine-grid GCI (%)': gci,
    }

# e: Medium minus fine (Pa) [2, 100]
# b: Ratio of successive differences (–) [1.4, 5]
# pf: Fine-grid pressure difference (Pa) [800, 4000]
# r: Grid refinement ratio (–) [1.35, 2]
cases = [
    [12.0, 3.0, 2000.0, 2.0],
    [80.0, 3.0, 2000.0, 2.0],
    [35.0, 2.4, 1450.0, 1.6],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [0, 0, 3, 0, 3]
        limits = {4: 2}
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
