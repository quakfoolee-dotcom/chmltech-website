"""ChemEverse UQ20. Independent capstone solution for the synthetic water test.

Run python UQ20_audit.py UQ20.csv to fit and lock a prediction from split 0.
Run python UQ20_audit.py UQ20.csv --reveal to evaluate split 1 afterwards.
Use --sigma 0.3 to change the assumed noise SD at fixed observations.
The default input file is UQ20_training.csv in this script's directory. Python 3.9+.

Use the 0.5 K RMSE screen for the trace and a nominal 95% interval at minute
12. Check the time pattern as a separate diagnostic. Never tune on split 1.
These teaching data are not a basis for operating equipment.
"""
import argparse
import csv
import math
from pathlib import Path

SIGMA = 0.20  # K, nominal independent measurement SD from the study protocol
F = 0.70      # power fraction of the held-out pulse
T = 12        # endpoint, min
BUDGET = 0.50 # K, full-trace RMSE screen


def records(filename, split):
    # Skip every row from the other split before converting its measurements.
    with filename.open(encoding='utf-8-sig', newline='') as stream:
        return [(float(r['time_min']), float(r['power_fraction']), float(r['rise_K']))
                for r in csv.DictReader(stream) if int(r['split']) == split]


def phi(t, k):
    return -math.expm1(-k*t)/k if k else t


def row(t, f, q, k):
    # Partial derivatives of the fitted mean with respect to q and k.
    return f*phi(t, k), f*q*((1+k*t)*math.exp(-k*t)-1)/(k*k)


def profile(training, k):
    basis = [f*phi(t, k) for t, f, _ in training]
    q = sum(w*y for w, (_, _, y) in zip(basis, training)) / sum(w*w for w in basis)
    rss = sum((y-q*w)**2 for w, (_, _, y) in zip(basis, training))
    return rss, k, q


def fit(training, sigma=SIGMA):
    if not math.isfinite(sigma) or sigma <= 0:
        raise ValueError("Choose a positive, finite measurement SD.")
    if len(training) < 3 or len({t for t, _, _ in training if t > 0}) < 2:
        raise ValueError('Use at least three rows including two distinct positive times.')
    grid = [profile(training, i/1000) for i in range(10, 301)]
    rss, k, q = min(grid)
    rss0, _, q0 = profile(training, 0)
    print('Calibration uses', len(training), 'training observations.')
    print('Loss model     q = %.6f K/min   k = %.6f /min   RSS = %.6f K²' % (q, k, rss))
    print('No-loss rival  q = %.6f K/min                  RSS = %.6f K²' % (q0, rss0))
    print('Calibration RMSE = %.6f K' % math.sqrt(rss/len(training)))
    print('Approximate AIC difference (loss minus rival) = %.4f' % (2+(rss-rss0)/sigma**2))
    print('Negative favours the loss model. This comparison assumes fixed known SD.')
    print('Time (min)   Loss residual (K)   No-loss residual (K)')
    for t, f, y in training:
        print('%10.2f   %17.4f   %20.4f' % (t, y-f*q*phi(t, k), y-f*q0*t))
    if k in (0.01, 0.30):
        raise ValueError('Grid-edge fit. Inspect physical bounds before forming intervals.')
    # Tenfold finer check around the optimum. Keep the original fit for parity.
    _, refined, _ = min(profile(training, k+j/10000) for j in range(-10, 11))
    print('Local refined k = %.5f /min. Forecast uses the original grid.' % refined)
    # Approximate one-parameter likelihood ratio set using chi-square(1).
    retained = [rate for ss, rate, _ in grid if (ss-rss)/sigma**2 <= 3.84146]
    print('95%% profile grid envelope for k = [%.4f, %.4f] /min' % (min(retained), max(retained)))
    if min(retained) == 0.01 or max(retained) == 0.30:
        print('Caution: profile reaches the search boundary.')
    # Invert the 2-by-2 normal matrix for a local, noise-inclusive prediction.
    H = [row(t, f, q, k) for t, f, _ in training]
    a = sum(x*x for x, y in H)
    b = sum(x*y for x, y in H)
    c = sum(y*y for x, y in H)
    det = a*c-b*b
    if det <= 1e-12*a*c:
        raise ValueError('Nearly singular local fit. Inspect parameter identifiability.')
    x, y = row(T, F, q, k)
    se = sigma*math.sqrt(1+(c*x*x-2*b*x*y+a*y*y)/det)
    predicted = F*q*phi(T, k)
    print('Locked endpoint forecast = %.6f K. Predictive SD = %.6f K' % (predicted, se))
    print('Approximate 95%% future-reading interval = [%.4f, %.4f] K' %
          (predicted-1.96*se, predicted+1.96*se))
    return q, k, se


def challenge(observed, q, k, se):
    observed = sorted(observed)
    if [t for t, _, _ in observed] != list(range(1, T+1)) or any(
            abs(f-F) > 1e-9 for _, f, _ in observed):
        raise ValueError('Expected the prescribed 12-minute, 70% verification pulse.')
    residuals = [v-F*q*phi(t, k) for t, _, v in observed]
    rmse = math.sqrt(sum(r*r for r in residuals)/len(residuals))
    print('Held-out residuals in time order (K), measured minus predicted')
    print(' '.join('%+.4f' % r for r in residuals))
    print('Held-out RMSE = %.6f K. Endpoint z = %+.4f' % (rmse, residuals[-1]/se))
    print('First and last six mean residuals = %+.4f, %+.4f K' %
          (sum(residuals[:6])/6, sum(residuals[6:])/6))
    if rmse <= BUDGET and abs(residuals[-1]) <= 1.96*se:
        print('Both numerical screens pass. Inspect the residual pattern before accepting transfer.')
    else:
        print('Withhold transfer. Investigate power, sensor zero and heat loss independently.')
    print('The interval is pointwise. Shared calibration errors correlate the residuals.')
    print('A fresh independent pulse is required to evaluate any modified model.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file', type=Path, nargs='?', default=Path(__file__).with_name('UQ20_training.csv'))
    parser.add_argument('--reveal', action='store_true')
    parser.add_argument('--sigma', type=float, default=SIGMA, help='Assumed known measurement SD in K')
    args = parser.parse_args()
    if not math.isfinite(args.sigma) or args.sigma<=0:
        parser.error('Choose a positive, finite measurement SD in K.')
    if args.reveal and not records(args.csv_file,1):
        parser.error('Use the combined UQ20.csv after reveal, not the training file.')
    if args.reveal:
        reference=args.csv_file.with_name('UQ20_training.csv')
        if not reference.exists() or records(reference,0)!=records(args.csv_file,0):
            parser.error('Save the original UQ20_training.csv beside the combined file. Calibration rows must match before validation.')
    print('Assumed SD = %.4f K' % args.sigma)
    locked = fit(records(args.csv_file, 0), args.sigma)
    if args.reveal:
        challenge(records(args.csv_file, 1), *locked)
