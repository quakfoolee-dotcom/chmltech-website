"""PSE20 independent synthetic challenge. Python 3.9+, no packages required.

Run python benchmark.py in a writable directory to create benchmark.csv.
No live process connection. All constants are invented for teaching.
See benchmark.md for units, equations and the decision protocol.
"""
import csv
from math import cos, exp, sin, sqrt
from statistics import fmean, stdev

# Time in minutes, volumes in L, solute in g/L, thermal duties in kJ/min.
VR, VE, VS = 5.0, 10.0 / 3.0, 4.0
CP = 4.2                       # volumetric heat capacity, kJ/(L K)
HEAT = 16.8                    # heater duty
RECOVERY = 0.8                 # mass fraction of exiting solute collected
INITIAL = (1.0, 1.0, 0.375, 25.0, 23.0)  # reactor, exchanger, separator, TR, TE
K_TRUE = 0.105                 # generator only, min^-1 at 25 deg C
NOISE, SHIFT = 0.025, 0.10     # g/L on feed basis
FLOW_GRID = tuple(i / 20 for i in range(15, 29))
QUALITY_LIMIT = 1.20           # g/L on feed basis, upper limit
RESERVE = 0.04                 # engineering allowance, g/L, set before fitting
PERSIST = 3


def feed(k):
    """Schedule applied on (k-1,k], recorded at k."""
    return 1.8 + 0.3 * sin(0.17 * k)


def inputs(k):
    """Generator-only raw feed temperature (deg C) and UA (kJ/min/K)."""
    tin = 19.0 + 3.0 * cos(0.14 * k)
    if k > 100:                 # withheld cold-side disturbance and fouling
        return tin - 1.0, 2.8
    return tin, 4.2


def rhs(state, flow, k):
    """Coupled balances. Cold side has negligible holdup and is well mixed."""
    cr, ce, cs, tr, te = state
    tin, ua = inputs(k)
    cap = flow * CP
    q = cap * ua / (cap + ua) * (te - tin)
    activity = exp(0.04 * (tr - 25))
    loss = K_TRUE * activity * cr
    return (flow * (feed(k) - cr) / VR - loss,
            flow * (cr - ce) / VE,
            flow * (ce - cs) / VS,
            (cap * (tin - tr) + q + HEAT) / (VR * CP),
            (cap * (tr - te) - q) / (VE * CP))


def add(x, h, dx):
    return tuple(a + h*b for a, b in zip(x, dx))


def plant_minute(x, flow, k, n=10):
    """Fourth-order Runge-Kutta with constant forcing within each minute."""
    h = 1.0 / n
    for _ in range(n):
        a = rhs(x, flow, k)
        b = rhs(add(x, h/2, a), flow, k)
        c = rhs(add(x, h/2, b), flow, k)
        d = rhs(add(x, h, c), flow, k)
        x = add(x, h/6, [i+2*j+2*l+m for i,j,l,m in zip(a,b,c,d)])
    return x


def signal(k):
    return NOISE * (sin(2.3 * k) + 0.5 * cos(0.67 * k))


def history(n=10):
    x = INITIAL
    rows = []
    for k in range(101):
        if k:
            x = plant_minute(x, 1., k, n)
        z = RECOVERY * x[2]
        y = z + signal(k)
        rows.append((x, z, y, y + (SHIFT if k >= 60 else 0.0)))
    return rows


def advance(x, flow, k, rate):
    """PSE20 candidate in volume coordinates. Only the scheduled inputs enter."""
    cr, ce, recovered = x
    ar = flow / VR
    ae = flow / VE
    az = flow / VS
    nominal_activity = 1 + 0.2 * cos(0.14 * k)
    cr = (1 - ar - rate * nominal_activity) * cr + ar * feed(k)
    ce = (1 - ae) * ce + ae * cr
    recovered = (1 - az) * recovered + az * RECOVERY * ce
    return cr, ce, recovered


def replay(training_y, adjust=True):
    """Read exactly 40 training observations. No held-out value can enter."""
    assert len(training_y) == 40
    rate, x = 0.08, (1., 1., 0.3)
    out = []
    for k in range(101):
        if k:
            x = advance(x, 1., k, rate)
        out.append(x[-1])
        if adjust and k < 40:
            rate = min(0.2, max(0.01, rate + 0.015*(x[-1] - training_y[k])))
    return out, x, rate


def errors(predicted, actual):
    e = [x-y for x, y in zip(predicted, actual)]
    return sqrt(fmean(r*r for r in e)), fmean(e), max(map(abs, e))


def monitor(residuals, centre, limit):
    """Count consecutive positive deviations. No retrospective alarm backdating."""
    run = 0
    flags = []
    for r in residuals:
        run = run+1 if r - centre > limit else 0
        flags.append(int(run >= PERSIST))
    return flags


def economics(flow, outputs):
    """Synthetic contribution over 60 one-minute intervals, in dollars."""
    assert len(outputs) == 60
    return sum(0.22 * flow * z - 0.07 * flow * feed(k)
               - 0.035 * flow**3 - 0.0004 * HEAT
               for k, z in enumerate(outputs, 101))


def propose(twin_start, rate):
    # All choices and the reserve are locked before the challenge-plant runs.
    predictions = {}
    for f in FLOW_GRID:
        x = twin_start
        z = []
        for k in range(101, 161):
            x = advance(x, f, k, rate)
            z.append(x[-1])
        predictions[f] = z
    feasible = [f for f, z in predictions.items() if max(z)+RESERVE <= QUALITY_LIMIT]
    if not feasible:
        raise ValueError("No candidate clears the margin. Withhold the recommendation.")
    pick = max(feasible, key=lambda f: economics(f, predictions[f]))
    return pick, predictions


def challenge(start, flow, n=10):
    z = []
    for k in range(101,161):
        start = plant_minute(start, flow, k, n)
        z.append(RECOVERY * start[2])
    return z


def verify():
    # At constant feed temperature and flow the net exchanger duty cancels.
    for f in (0.75, 1., 1.4):
        k = 0
        tin, ua = inputs(k)
        cap = f * CP
        te = tin + HEAT / cap
        tr = te + ua / (cap + ua) * (te - tin)
        cr = feed(k) / (1 + K_TRUE*exp(0.04*(tr-25))*VR/f)
        assert max(map(abs, rhs((cr, cr, cr, tr, te), f, k))) < 1e-12
        for k in (1,33,100,101,160):
            cr, ce, cs, tr, te = INITIAL
            dc, de, ds, dt, dh = rhs(INITIAL,f,k)
            consumed = K_TRUE*exp(0.04*(tr-25))*cr*VR
            assert abs(VR*dc+VE*de+VS*ds - f*(feed(k)-cs)+consumed) < 1e-12
            assert abs(CP*(VR*dt+VE*dh) - cap*(inputs(k)[0]-te)-HEAT) < 1e-12
    assert monitor([0,1,1,1,1,0],0,.5) == [0,0,0,1,1,0]
    assert monitor([-1]*5,0,.5) == [0]*5


def main():
    verify()
    h = history()
    truth = [row[1] for row in h]
    training = [row[3] for row in h[:40]]
    nominal = replay(training, False)[0]
    fitted, end, rate = replay(training)
    print(f"Frozen effective rate {rate:.7f} /min")
    for start, stop in [(40,60),(60,101)]:
        for name, pred in [('nominal', nominal), ('fitted', fitted)]:
            vals = errors(pred[start:stop],truth[start:stop])
            print(f"{start}-{stop-1} {name} RMSE, bias, max abs (g/L)", *('%.6f'%x for x in vals))
    reference_errors = [h[k][3] - fitted[k] for k in range(40,60)]
    centre = fmean(reference_errors)
    limit = max(0.045, 3*stdev(reference_errors))
    print(f"Validation centre {centre:.6f}, upper threshold {centre+limit:.6f} g/L")
    alarms = []
    for col, name in [(2,'healthy'),(3,'shifted')]:
        flags = monitor([h[k][col]-fitted[k] for k in range(60,101)], centre, limit)
        alarms.append(flags)
        events = [j+60 for j,v in enumerate(flags) if v and (j==0 or not flags[j-1])]
        print(name,'onsets',events,'flagged samples',sum(flags))
    pick, predictions = propose(end, rate)
    print("Frozen choice (L/min)",pick)
    observed = {f: challenge(h[-1][0], f) for f in FLOW_GRID}
    allowed = [f for f in FLOW_GRID if max(observed[f]) <= QUALITY_LIMIT]
    if allowed:
        best = max(allowed, key=lambda f: economics(f,observed[f]))
        print("Hindsight only (L/min)",best)
    print("Chosen forecast and withheld peak (g/L)",max(predictions[pick]),max(observed[pick]))
    print("Withheld sampled quality limit met", max(observed[pick]) <= QUALITY_LIMIT)
    print("Withheld RMSE, bias, max abs (g/L)", *errors(predictions[pick],observed[pick]))
    worst_under = max(a-b for a,b in zip(observed[pick], predictions[pick]))
    print("Largest underprediction (g/L)", worst_under)
    print("Reserve covers all sampled shortfalls", worst_under <= RESERVE)
    print("Chosen forecast and withheld contribution ($)",economics(pick,predictions[pick]),economics(pick,observed[pick]))
    fine = history(20)
    delta = max(abs(row[1]-f[1]) for row,f in zip(h,fine))
    for f in FLOW_GRID:
        other = challenge(fine[-1][0],f,20)
        delta = max(delta, max(abs(a-b) for a,b in zip(observed[f],other)))
    print(f"Largest change on halving RK4 step {delta:.3g} g/L")
    assert delta < 1e-6
    assert all(0 < min(state[:3]) for state, *_ in h)
    with open("benchmark.csv","w",newline="",encoding="utf-8") as out:
        w = csv.writer(out)
        w.writerow(["period","minute","flow_L_min","feed_g_L","reading_g_L","healthy_g_L",
                    "nominal_g_L","fitted_g_L","truth_g_L","alarm_healthy","alarm_shifted",
                    "choice","predicted_peak_g_L","observed_peak_g_L","predicted_USD","observed_USD",
                    "forecast_pass_with_reserve","observed_pass"])
        for k in range(101):
            period = 'fit' if k<40 else 'validation' if k<60 else 'detector_test'
            flags = [a[k-60] for a in alarms] if k>=60 else ['','']
            w.writerow([period,k,1,feed(k),h[k][3],h[k][2],nominal[k],fitted[k],truth[k],*flags]+['']*7)
        for f in FLOW_GRID:
            pred, actual = predictions[f], observed[f]
            w.writerow(['decision','',f]+['']*8+[int(f==pick),max(pred),max(actual),
                      economics(f,pred),economics(f,actual),
                      int(max(pred)+RESERVE<=QUALITY_LIMIT),int(max(actual)<=QUALITY_LIMIT)])
        for j in range(60):
            w.writerow(['withheld',101+j,pick,feed(101+j),'','','',predictions[pick][j],
                        observed[pick][j],'','',1]+['']*6)


if __name__ == '__main__':
    main()
