"""Run beside WPN20_routes.csv. Extend with the three disruptions in the design brief."""
from csv import DictReader
from pathlib import Path
def plan(upstream, terminal, fraction, annual_charge, fee=2.0):
    tail = 800 - upstream
    assert 0 <= terminal <= min(220, tail) and 0 <= fraction <= 1
    fresh = 1000 - upstream - terminal * fraction
    liquid = tail - terminal
    losses = 200 + terminal * (1 - fraction)
    assert abs(fresh - losses - liquid) < 1e-8
    annual = annual_charge + 330 * (fresh * 1.5 + liquid * fee)
    return fresh, liquid, losses, annual
if __name__ == "__main__":
    with Path(__file__).with_name("WPN20_routes.csv").open() as f:
        for row in DictReader(f):
            print(row['route'], plan(*[float(q) for k,q in row.items() if k != 'route']))
