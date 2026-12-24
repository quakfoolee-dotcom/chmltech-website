"""Volume fractions, sensor-pole profiles and balances from the written fields. Usage: python3 post.py case [t0]  (averages all times >= t0)"""
import json, os, re, sys
import numpy as np
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foamio as F, case as C
def post(name, t0=0.0, save=True):
    d = os.path.join(HERE, "cases", name); o = json.load(open(d + "/case.json")); g = o["gas"]; m = F.Mesh(d)
    ts = sorted((t for t in os.listdir(d) if re.fullmatch(r"[\d.]+", t) and float(t) >= max(t0, 1e-9)), key=float)
    Mg, Ma = C.W_[g], C.W_["AIR"]; X = lambda Y: (Y / Mg) / (Y / Mg + (1 - Y) / Ma); inn = (m.C[:, 0] < C.A) & (m.C[:, 2] < C.H)
    xs, flux, vin = [], [], []
    for t in ts:
        Y, _ = F.read_field(d, t, g, m); x = X(np.clip(Y, 0, 1)); xs.append(x)
        s = F._body(f"{d}/{t}/phi"); n, a = F._list_start(s); phi = np.array(s[a:s.index(")", a)].split(), float)
        f = np.where(np.abs(m.Cf[:m.nint, 0] - C.A) < 1e-6)[0]; sg = np.sign(m.Sf[f, 0]); up = np.where(phi[f] > 0, m.owner[f], m.neigh[f]); flux.append(2 * float((phi[f] * sg * Y[up]).sum())); q = phi[f] * sg; vin.append(-2 * float(q[q < 0].sum()) / 1.204)
    x = np.mean(xs, 0); z = m.C[:, 2]; tree = cKDTree(m.C)
    def pole(px, py, zs): i = tree.query(np.c_[np.full(len(zs), px), np.full(len(zs), py), zs])[1]; return (100 * x[i]).tolist(), (100 * np.std([a[i] for a in xs], 0)).tolist()
    zs = np.linspace(.03, 2.08, 60); plume = np.hypot(m.C[:, 0] - .48, m.C[:, 1]) < .2 + 0 * z
    zc = np.unique(np.round(z[inn], 5)); lay = [float(100 * np.average(x[(np.abs(z - a) < 1e-4) & inn & ~plume], weights=m.V[(np.abs(z - a) < 1e-4) & inn & ~plume])) for a in zc]
    q = o["Q"] / 60000 * 1.0; mdot = q * P0N * Mg
    r = dict(o, times=[ts[0], ts[-1], len(ts)], z=zs.tolist(), pole1=pole(.12, .36, zs), pole2=pole(.84, .36, zs), zlay=zc.tolist(), lay=lay, max_away=float(100 * x[inn & ~plume].max()), top=float(np.mean([pole(.12, .36, [2.05])[0][0], pole(.84, .36, [2.05])[0][0]])),
             vol_mean=float(100 * np.average(x[inn], weights=m.V[inn])), out_ratio=float(np.mean(flux) / mdot), air_in=float(np.mean(vin)), V4=float(2 * m.V[inn & (x > .04)].sum()), V1=float(2 * m.V[inn & (x > .01)].sum()))
    def pk(a, p): i = tree.query(np.c_[np.full(60, p), np.full(60, .36), zs])[1]; return 100 * float(a[i].max())
    r['hist'] = [(float(t), (pk(a, .12) + pk(a, .84)) / 2, float(fl / mdot)) for t, a, fl in zip(ts, xs, flux)]      # sensor peak and mass balance at each saved time
    r['peak1'], r['peak2'] = max(r['pole1'][0]), max(r['pole2'][0]); r['peak'] = (r['peak1'] + r['peak2']) / 2
    a = np.array(lay); r["h_int"] = float(np.interp(.5 * r["top"], a, zc)) if a.max() > .5 * r["top"] else None
    lg = open(d + "/log.solve").read(); r["cpu"] = float(re.findall(r"ExecutionTime = ([\d.]+)", lg)[-1])
    if save: json.dump(r, open(d + "/post.json", "w"))
    return r
P0N = 101325 / (8314.46 * 273.15)      # kmol/Nm3
if __name__ == "__main__":
    r = post(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 0); print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items() if k not in ("z", "pole1", "pole2", "zlay", "lay")})
    print([(round(a, 2), round(b, 2)) for a, b in zip(r["zlay"][::5], r["lay"][::5])])
