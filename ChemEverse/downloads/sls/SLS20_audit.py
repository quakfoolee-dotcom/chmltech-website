"""Fit the wash clearance using the training CSV. Optionally score a frozen fit on a second CSV."""
from argparse import ArgumentParser
from csv import reader
from math import exp, log, log1p, isfinite, sqrt, fsum
from pathlib import Path

FIELDS = ['time_h','area_m2','initial_flux_L_m2_h','decay_per_h','feed_mg_L','final_mg_L']

def load(path):
    records = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = reader(stream)
        if next(rows, None) != FIELDS:
            raise ValueError(f"Expected header {','.join(FIELDS)} in {path}")
        for number, row in enumerate(rows, 2):
            if not row:
                continue
            values = list(map(float, row))
            if len(values) != 6 or not all(map(isfinite, values)) or min(values[1:]) <= 0 or values[0] < 0:
                raise ValueError(f"Invalid measurements in {path} on row {number}")
            time, area, flux, decay, feed, observed = values
            dose = area * flux * log1p(decay * time) / (1000 * decay)
            records.append((dose, feed * 2 ** .2, observed))
    if not records:
        raise ValueError(f"No records in {path}")
    return records

def fit(training):
    denominator = fsum(n*n for n, start, y in training)
    if denominator == 0:
        raise ValueError("Clearance requires at least one positive training dose")
    return fsum(n*log(start/y) for n, start, y in training) / denominator

def score(name, rows, k):
    print(name, 'in mg/L')
    print('Row   Predicted   Observed    Predicted minus observed')
    errors = []
    for i, (dose, start, observed) in enumerate(rows, 1):
        prediction = start * exp(-k*dose)
        errors.append(prediction-observed)
        print(f'{i:3d} {prediction:11.5f} {observed:11.5f} {errors[-1]:+12.5f}')
    print(f'RMSE = {sqrt(fsum(e*e for e in errors)/len(errors)):.6f}')
    print(f'MAE  = {fsum(map(abs, errors))/len(errors):.6f}')
    print(f'Bias = {fsum(errors)/len(errors):+.6f}')

if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('training', type=Path)
    parser.add_argument('validation', type=Path, nargs='?')
    args = parser.parse_args()
    train = load(args.training)
    clearance = fit(train)
    print(f'Frozen clearance = {clearance:.9f} per DV')
    score('Training', train, clearance)
    if args.validation:
        score('Validation', load(args.validation), clearance)
