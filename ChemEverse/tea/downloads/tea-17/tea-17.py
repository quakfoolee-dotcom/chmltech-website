# TEA17 · Build, toll, license or partner
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(s, p, t, b, r, c):
    if type(s) not in (int, float) or not 10 <= s <= 180:
        raise ValueError('Sales (t/y) must be in [10, 180]')
    if type(p) not in (int, float) or not 40 <= p <= 90:
        raise ValueError('Net price ($/kg) must be in [40, 90]')
    if type(t) not in (int, float) or not 25 <= t <= 65:
        raise ValueError('All-in toll rate ($/kg sold) must be in [25, 65]')
    if type(b) not in (int, float) or not 0 <= b <= 130:
        raise ValueError('Minimum bill (t/y) must be in [0, 130]')
    if type(r) not in (int, float) or not 0.01 <= r <= 0.2:
        raise ValueError('Royalty (fraction) must be in [0.01, 0.2]')
    if type(c) not in (int, float) or not 2000 <= c <= 12000:
        raise ValueError('Owned plant ($k) must be in [2000, 12000]')
    own = s*(p-18/.675)-1800-c*.1/(1-1.1**(-10))  # Owned annual value ($k/y)
    toll = s*p-max(s,b)*t-150  # Toll annual value ($k/y)
    lic = s*p*r-70  # Licence annual value ($k/y)
    joint = own*.5-50  # Sponsor JV value ($k/y)
    best = max(0,own,toll,lic,joint)  # Best annual value ($k/y)
    edge = own-best  # Ownership gap ($k/y)
    return {
        'Owned annual value ($k/y)': own,
        'Toll annual value ($k/y)': toll,
        'Licence annual value ($k/y)': lic,
        'Sponsor JV value ($k/y)': joint,
        'Best annual value ($k/y)': best,
        'Ownership gap ($k/y)': edge,
    }

def model(s, p, t, b, r, c):
    # Ordered outputs for numerical sweeps
    return tuple(solve(s, p, t, b, r, c).values())

# s: Sales (t/y) [10, 180]
# p: Net price ($/kg) [40, 90]
# t: All-in toll rate ($/kg sold) [25, 65]
# b: Minimum bill (t/y) [0, 130]
# r: Royalty (fraction) [0.01, 0.2]
# c: Owned plant ($k) [2000, 12000]
CASE_A = [90, 52, 42, 60, 0.08, 8000]
CASE_B = [150, 52, 42, 60, 0.08, 8000]
CASE_C = [90, 52, 56, 60, 0.08, 8000]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
