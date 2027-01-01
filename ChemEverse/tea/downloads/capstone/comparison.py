"""Rebuild the synthetic committee cases. Run with Python 3.10 or newer."""
from pathlib import Path
from csv import DictReader, DictWriter
from math import isclose
here = Path(__file__).resolve().parent

def pilot():
    with (here / 'pilot.csv').open() as f:
        lots = list(DictReader(f))
    def kg(key):
        return sum(float(x[key]) for x in lots)
    mass = kg('dry_powder_kg')
    print('Powder / feed', mass / kg('dry_feed_kg'))
    for correction in [-.2, 0, .2]:
        passed = [x for x in lots if float(x['conductivity_S_per_m']) + correction >= 10
                  and float(x['purity_mass_pct']) >= 98]
        accepted = sum(float(x['dry_powder_kg']) for x in passed)
        print('Correction, lot share, mass share', correction, len(passed)/len(lots), accepted/mass)

def dated(route, delay=0, fee=42., price=52., demand=90., rate=.1,
          recovery=.75, quality=.9, availability=.8, feed_cost=18., budget=8000.):
    """Cash in thousands of constant Canadian dollars. Volumes in dry tonnes."""
    if not isinstance(delay, int) or not 0 <= delay < 10:
        raise ValueError('Use zero to nine complete lost selling years.')
    assert route in ('owned', 'toll') and 0 <= delay < 10
    assert 0 < recovery <= 1 and 0 < quality <= 1 and 0 <= availability <= 1
    assert min(price, fee, demand, feed_cost, budget) >= 0 and rate >= 0
    own = route == 'owned'
    cap = budget if own else 0.
    plateau = min(demand, 200 * recovery * quality * availability)
    wc = 0.
    npv = cumulative = -cap
    peak = cap
    rows = []
    for year in range(1,11):
        k = year - delay
        ramp = 0 if k <= 0 else .5 if k == 1 else .8 if k == 2 else 1.
        sales = plateau * ramp
        revenue = sales * price
        # Toll quote includes the contractor's yield loss and all feed.
        conversion = (sales * feed_cost / (recovery * quality) if own
                      else fee * max(sales, 60) if k > 0 else 0.)
        margin = revenue - conversion - (1800 if own else 150)
        tax = .25 * max(margin - cap / 10, 0)
        closing = 0 if year == 10 else (45 * revenue - (10 if own else 30) * conversion) / 365
        change = closing - wc
        wc = closing
        cash = margin - tax - change - (100 if own else 0) - (200 if own and year == 10 else 0)
        service = (.08 + .06 * (.4 - .08 * (year-1))) * cap if year <= 5 else 0.
        npv += cash / (1 + rate)**year
        cumulative += cash
        peak = max(peak, -cumulative)
        rows.append(dict(route=route, delay=delay, year=year, accepted_t=sales,
                         revenue=revenue, conversion=conversion, surplus=margin, tax=tax,
                         delta_WC=change, FCF=cash, service=service,
                         DSCR=cash/service if service else '', equity=cash-service))
    assert abs(sum(row['delta_WC'] for row in rows)) < 1e-8
    return npv, peak, rows

def floor(route, **kwargs):
    low, high = 0., 1500.
    if dated(route, price=high, **kwargs)[0] < 0:
        raise ValueError('No price inside bracket')
    for _ in range(55):
        p = (low + high) / 2
        if dated(route, price=p, **kwargs)[0] >= 0:
            high = p
        else:
            low = p
    return high

if __name__ == '__main__':
    pilot()
    records = []
    for delay, fee in [(0,42), (2,49)]:
        for route in ['owned', 'toll']:
            npv, peak, rows = dated(route, delay, fee)
            records.extend(rows)
            print(route, delay, 'NPV, peak funding ($k), price ($/kg)',
                  round(npv,3), round(peak,3), round(floor(route, delay=delay, fee=fee),4))
    assert isclose(dated('owned')[0], -7394.24379189, abs_tol=1e-6)
    assert isclose(floor('owned'), 70.2060041, abs_tol=1e-6)
    assert isclose(dated('owned', price=70.21)[2][0]['equity'], -1129.195, abs_tol=.001)
    with (here/'annual_comparison.csv').open('w',newline='') as f:
        output = DictWriter(f,fieldnames=records[0].keys())
        output.writeheader()
        output.writerows(records)
