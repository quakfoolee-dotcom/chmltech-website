# TEA09 · Ramp-up and working capital
# Synthetic teaching cases. Units below. $ = CAD, $k = $1,000, US$k = US$1,000.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(days, r, q, p, i, d, o):
    if type(days) not in (int, float) or not 0 <= days <= 150:
        raise ValueError('Receivable days (d) must be in [0, 150]')
    if type(r) not in (int, float) or not 0.1 <= r <= 1:
        raise ValueError('Ramp share (fraction) must be in [0.1, 1]')
    if type(q) not in (int, float) or not 30 <= q <= 108:
        raise ValueError('Contract volume (t/y) must be in [30, 108]')
    if type(p) not in (int, float) or not 35 <= p <= 90:
        raise ValueError('Net price ($/kg) must be in [35, 90]')
    if type(i) not in (int, float) or not 0 <= i <= 80:
        raise ValueError('Inventory days (d) must be in [0, 80]')
    if type(d) not in (int, float) or not 0 <= d <= 90:
        raise ValueError('Payable days (d) must be in [0, 90]')
    if type(o) not in (int, float) or not 0 <= o <= 1200:
        raise ValueError('Opening balance ($k) must be in [0, 1200]')
    rev = q*r*p  # Annual revenue ($k/y)
    cost = q*r*18/.675  # Variable spend ($k/y)
    ar = rev*days/365  # Receivables ($k)
    stock = cost*i/365  # Inventory ($k)
    ap = cost*d/365  # Payables ($k)
    wc = ar+stock-ap  # Working capital ($k)
    inc = wc-o  # Cash absorbed ($k)
    net = rev-cost-1800-inc  # Operating cash for year ($k)
    return {
        'Annual revenue ($k/y)': rev,
        'Variable spend ($k/y)': cost,
        'Receivables ($k)': ar,
        'Inventory ($k)': stock,
        'Payables ($k)': ap,
        'Working capital ($k)': wc,
        'Cash absorbed ($k)': inc,
        'Operating cash for year ($k)': net,
    }

def model(days, r, q, p, i, d, o):
    # Ordered outputs for numerical sweeps
    return tuple(solve(days, r, q, p, i, d, o).values())

# days: Receivable days (d) [0, 150]
# r: Ramp share (fraction) [0.1, 1]
# q: Contract volume (t/y) [30, 108]
# p: Net price ($/kg) [35, 90]
# i: Inventory days (d) [0, 80]
# d: Payable days (d) [0, 90]
# o: Opening balance ($k) [0, 1200]
CASE_A = [45, 0.5, 90, 52, 20, 30, 0]
CASE_B = [90, 0.5, 90, 52, 20, 30, 0]
CASE_C = [45, 1, 90, 52, 20, 30, 408.98630137]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
