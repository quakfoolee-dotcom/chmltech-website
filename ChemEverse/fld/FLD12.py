# FLD12 · Entrainment, elutriation and cyclone recovery
# Units are specified on the inputs and outputs. Use the stated lesson domain.
from math import exp, log, sqrt, pi

def solve(x, cut, F, df):
    if not (0.02 <= x <= 0.55):
        raise ValueError('Fine mass fraction (–) must be in [0.02, 0.55]')
    if not (8.0 <= cut <= 45.0):
        raise ValueError('Cyclone cut size (µm) must be in [8, 45]')
    if not (80.0 <= F <= 600.0):
        raise ValueError('Entrained feed (kg/h) must be in [80, 600]')
    if not (8.0 <= df <= 35.0):
        raise ValueError('Fine size (µm) must be in [8, 35]')
    ef = 1/(1+(cut/df)**2)  # Fine recovery (–)
    ec = 1/(1+(cut/120)**2)  # Coarse recovery (–)
    fine = F*x*(1-ef)  # Fine escape (kg/h)
    coarse = F*(1-x)*(1-ec)  # Coarse escape (kg/h)
    lost = fine+coarse  # Total escape (kg/h)
    return {
        'Fine recovery (–)': ef,
        'Coarse recovery (–)': ec,
        'Fine escape (kg/h)': fine,
        'Coarse escape (kg/h)': coarse,
        'Total escape (kg/h)': lost,
    }

# x: Fine mass fraction (–) [0.02, 0.55]
# cut: Cyclone cut size (µm) [8, 45]
# F: Entrained feed (kg/h) [80, 600]
# df: Fine size (µm) [8, 35]
cases = [
    [0.08, 20.0, 250.0, 15.0],
    [0.32, 20.0, 250.0, 15.0],
    [0.25, 14.0, 400.0, 20.0],
]
if __name__ == '__main__':
    for name, values in zip('ABC', cases):
        print('Case', name)
        # Round only when printing. Keep full precision in solve().
        places = [4, 4, 2, 2, 2]
        limits = {4: 30}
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
