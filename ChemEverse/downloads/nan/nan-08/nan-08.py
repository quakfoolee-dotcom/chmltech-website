# NAN08 · Graphene and graphene oxide synthesis
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(feed, rec, oc, water):
    if not 2 <= feed <= 20:
        raise ValueError('Dry feed carbon (kg) must be in [2, 20]')
    if not 0.4 <= rec <= 1:
        raise ValueError('Carbon recovery (fraction) must be in [0.4, 1]')
    if not 0.08 <= oc <= 0.7:
        raise ValueError('Atomic O:C (mol/mol) must be in [0.08, 0.7]')
    if not 0 <= water <= 0.6:
        raise ValueError('Product water (wet fraction) must be in [0, 0.6]')
    carbon = feed*rec  # Recovered carbon (kg)
    oxygen = carbon*(16/12)*oc  # Oxygen mass (kg)
    dry = carbon+oxygen  # Dry binary product (kg)
    wet = dry/(1-water)  # Wet product (kg)
    yieldm = 100*dry/feed  # Dry mass yield (%)
    lost = feed-carbon  # Carbon lost from product (kg)
    return {
        'Recovered carbon (kg)': carbon,
        'Oxygen mass (kg)': oxygen,
        'Dry binary product (kg)': dry,
        'Wet product (kg)': wet,
        'Dry mass yield (%)': yieldm,
        'Carbon lost from product (kg)': lost,
    }

def model(feed, rec, oc, water):
    # Ordered outputs for numerical sweeps
    return tuple(solve(feed, rec, oc, water).values())

# feed: Dry feed carbon (kg) [2, 20]
# rec: Carbon recovery (fraction) [0.4, 1]
# oc: Atomic O:C (mol/mol) [0.08, 0.7]
# water: Product water (wet fraction) [0, 0.6]
CASE_A = [10, 0.82, 0.4, 0.12]
CASE_B = [10, 0.68, 0.65, 0.35]
CASE_C = [10, 0.95, 0.08, 0.04]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
