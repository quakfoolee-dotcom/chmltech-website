"""Live figures of the three gas-flow CFD papers: markup and data from the solved fields.
Writes content/journal/live/{pkb57,hle58,bbl59}.html. Usage: python3 gas_live.py [pkb57 ...]"""
import importlib.util, json, math, os, sys
import numpy as np
from scipy.interpolate import griddata
HERE = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(HERE, "..", "proc", "models"); LIVE = os.path.join(HERE, "..", "live")
def load(d, n):
    s = importlib.util.spec_from_file_location(f"{d}_{n}", f"{M}/{d}/{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
F = load("packedbed", "foamio")
R = lambda d: json.load(open(f"{M}/{d}/results.json"))
def grid(x, y, vals, gx, gy, method="linear"):
    X, Y = np.meshgrid(gx, gy); out = []
    for v in vals:
        a = griddata((x, y), v, (X, Y), method=method)
        if method == "linear": b = griddata((x, y), v, (X, Y), method="nearest"); a = np.where(np.isnan(a), b, a)
        out.append(a)
    return out
def ints(a, k=1): return np.round(np.asarray(a) * k).astype(int).ravel().tolist()
# "[ " keeps the page builder from reading number pairs in the data as citations
def write(name, D, label, key, lo, hi, w, h):
    tabs = "".join(f'<button type="button" class="gl-tab" data-v="{i}" aria-pressed="{str(i == 0).lower()}">{c["tab"]}</button>' for i, c in enumerate(D["cases"])) + '<button type="button" class="gl-tab" data-v="all" aria-pressed="false">Compare all</button>'
    for c in D["cases"]: del c["tab"]
    g = ",".join("rgb(%d,%d,%d)" % tuple(c) for c in D["palette"])
    open(f"{LIVE}/{name}.html", "w").write(f'''<link rel="stylesheet" href="../assets/css/gaslive.css">
<div class="gl" id="{name}" hidden>
<div class="gl-tabs" role="group" aria-label="Choose a view">{tabs}</div>
<div class="gl-body"><div><canvas class="gl-canvas" width="{w}" height="{h}" role="img" aria-label="{label}"></canvas><div class="gl-keyrow"><span>{lo}</span><span class="gl-key" style="background:linear-gradient(90deg,{g})"></span><span>{hi}</span></div><div class="gl-kname">{key}</div></div>
<div class="gl-side"><h4 class="gl-h"></h4><svg class="gl-chart" viewBox="0 0 440 280" role="img" aria-label="Chart with the chosen case marked"></svg><div class="gl-read" aria-live="polite"></div><p class="gl-note"></p></div></div>
<script type="application/json" class="gl-data">{json.dumps(D, separators=(",", ":"), ensure_ascii=False).replace("[", "[ ")}</script>
</div>
<script src="../assets/js/gaslive.js" defer></script>
'''); print(name, round(os.path.getsize(f"{LIVE}/{name}.html") / 1e3), "kB")

def pkb57():
    r = R("packedbed"); C = r["cases"]; cs = []; nx, ny = 101, 80; gr = np.linspace(-.5, .5, nx); gx = np.linspace(-.3, .5, ny + 1)[:-1] + .005
    for n, tab, note in (("base", "100 mm nozzle", "The jet reaches the bed almost undiminished and drives gas into the centre."), ("dn20", "200 mm nozzle", "Doubling the nozzle cuts the velocity head by a factor of 16."), ("dn30", "300 mm nozzle", "The bed is close to even from the top down."), ("baf20", "With baffle", "The baffle turns the jet. The gas runs to the wall and enters the bed there, so the peak is lower but the flow is still uneven.")):
        d = f"{M}/packedbed/cases/{n}"; m = F.Mesh(d); t = max((q for q in os.listdir(d) if q.isdigit()), key=int); U, _ = F.read_field(d, t, "U", m); x, q = m.C[:, 0], np.hypot(m.C[:, 1], m.C[:, 2]); s = (x > -.42) & (x < .65); o = C[n]
        a, b = grid(x[s], q[s], (U[s, 0], U[s, 1]), gx, np.abs(gr)); a, b = a.T, b.T * np.sign(gr); X = gx[:, None]
        f = np.where(X >= 0, np.clip(a / o["U0"] / 2 * 100, 0, 100), -1); hd = X < 0; sp = np.hypot(a, b); k = np.where(hd, 1.0 / np.maximum(sp, 1e-6) * (sp / o["Un"]) ** .5, 1 / o["U0"] * .28)       # streak speed: square-root scale in the head space, true ratio in the bed
        ln = [dict(c="#0B2A5A", w=2, p=[[0, 30], [nx, 30]])]
        if o["baffle"]: rb = o["baffle"] / 2; yb = 30 - (.3 - .05) * 100; f[np.abs(gx + .245) < .006][:, np.abs(gr) < rb] = -2; ln.append(dict(c="#0B2A5A", w=5, p=[[(.5 - rb) * 101, yb + .5], [(.5 + rb) * 101, yb + .5]]))
        cs.append(dict(tab=tab, short=tab, sum=f"unevenness {100*o['cov0']:.0f}%", title=tab, note=note, nx=nx, ny=ny, asp=1, f=ints(f), u=[round(float(v), 2) for v in (b * k).ravel()], v=[round(float(v), 2) for v in (a * k).ravel()], src=[(.5 - o["dn"] / 2) * nx, 0, (.5 + o["dn"] / 2) * nx, 4], srcp=.45, lines=ln, at=None if o["baffle"] else [o["M"], 100 * o["cov0"]],
            read=[["Jet velocity", f"{o['Un']:.1f} m/s"], ["M", f"{o['M']:.2f}"], ["Unevenness at bed top", f"{100*o['cov0']:.0f}%"], ["Peak ÷ average", f"{o['umax0']:.1f}"], ["Falls below 1% at", f"{1e3*o['z1']:.0f} mm"], ["Lead at the fastest point", f"{1e3*o['lead']:.0f} mm"]]))
    mm = np.logspace(math.log10(.05), math.log10(30), 30); others = [[o["M"], 100 * o["cov0"]] for n, o in C.items() if not o["baffle"] and o["lev"] == 1 and n not in ("darcy", "prof7", "base", "dn20", "dn30") and o["M"] < 30 and o["cov0"] < 1]
    D = dict(cases=cs, palette=[[43, 103, 172], [140, 190, 220], [250, 246, 200], [246, 160, 90], [190, 35, 40]], streaks=170, vmin=.02, life=3.2, trail=7, speed=34, ink="#0B2A5A", smooth=1, cols=2, all=dict(title="Four inlets, one bed", note="Same vessel, bed and flow. Only the inlet changes.", read=[[c["short"], c["sum"].replace("unevenness ", "") + " uneven"] for c in cs]),
        chart=dict(x=dict(min=.05, max=30, log=1, ticks=[.1, 1, 10], name="M, jet head ÷ resistance of the top layer"), y=dict(min=2, max=100, log=1, ticks=[3, 10, 30, 100], name="Unevenness (%)"), lines=[dict(c="#0B2A5A", d="6 4", p=[[float(a), 100 * r["fit"]["A"] * float(a) ** r["fit"]["n"]] for a in mm if 2 < 100 * r["fit"]["A"] * a ** r["fit"]["n"] < 100])], pts=[dict(c="#9DB4CC", p=others)], legend=[dict(k="line", c="#0B2A5A", d="6 4", t="Fit, Eq. (5)"), dict(k="dot", c="#9DB4CC", t="Other cases"), dict(k="dot", c="#E07A3A", t="Cases shown here")]))
    write("pkb57", D, "Solved gas flow from the inlet nozzle into the top of the packed bed", "Colour in the bed: downward velocity ÷ average. Streaks move with the solved flow; their speed above the bed is compressed so the slow regions stay visible.", "0", "2 or more", 660, 540)

def hle58():
    sys.path.insert(0, f"{M}/h2vent"); hand = load("h2vent", "hand"); r = R("h2vent"); C = r["cases"]; cs = []; W = {"H2": 2.01588, "AIR": 28.96}; nx, ny = 75, 130; gx = np.linspace(0, 1.5, nx + 1)[:-1] + .01; gz = np.linspace(2.6, 0, ny + 1)[1:] + .01
    for n, tab, note in (("H2_h27_q70", "Leak at 0.27 m", "A long rise mixes the plume well. The layer is deep and weaker, but still just above 4%."), ("H2_h138_q70", "Leak at 1.38 m", "The same leak has less height to mix in. The layer is thinner and much richer."), ("H2_h197_q70", "Leak at 1.97 m", "The gas spreads as a thin film under the roof. Neither method is reliable here: the CFD value is likely to be too low.")):
        o = C[n]; d = f"{M}/h2vent/cases/{n}"; m = F.Mesh(d); ts = [t for t in os.listdir(d) if t.isdigit() and int(t) >= 4500]; Y = np.mean([np.clip(F.read_field(d, t, "H2", m)[0], 0, 1) for t in ts], 0); U = np.mean([F.read_field(d, t, "U", m)[0] for t in ts], 0); X = 100 * (Y / W["H2"]) / (Y / W["H2"] + (1 - Y) / W["AIR"])
        s = m.C[:, 1] < .0075; c, u, v = grid(m.C[s, 0], m.C[s, 2], (X[s], U[s, 0], U[s, 2]), gx, gz); GX, GZ = np.meshgrid(gx, gz); f = np.clip(np.log10(np.maximum(c, .1) / .1) / np.log10(300) * 100, 0, 100)
        solid = ((np.abs(GX - .97) < .011) & (GZ > .19) & (GZ < 1.91)) | ((GZ > 2.10) & (GX < .98)) | ((np.abs(GX - .48) < .016) & (GZ < o["h"])); f = np.where(solid, -2, f); sp = np.hypot(u, v); k = np.sqrt(np.minimum(sp, 1.5)) / np.maximum(sp, 1e-6)
        X_ = lambda q: q / .02; Z_ = lambda q: (2.6 - q) / .02; wl = dict(c="#0B2A5A", w=3); ln = [dict(wl, p=[[X_(.97), Z_(2.1)], [0.4, Z_(2.1)], [0.4, Z_(0) - .3], [X_(.97), Z_(0) - .3]]), dict(wl, p=[[X_(.97), Z_(.19)], [X_(.97), Z_(1.91)]]), dict(c="#718096", w=4, p=[[X_(.48), Z_(0)], [X_(.48), Z_(o["h"])]])]
        cs.append(dict(tab=tab, short=tab, sum=f"sensors {o['peak']:.1f}%", title=f"{tab}: 70 NL/min of hydrogen", note=note, nx=nx, ny=ny, asp=1, f=ints(f), u=[round(float(q), 2) for q in (u * k).ravel()], v=[round(float(-q), 2) for q in (v * k).ravel()], src=[X_(.44), Z_(o["h"] + .12), X_(.52), Z_(o["h"])], srcp=.25, lines=ln, at=[o["h"], o["peak"]] if o["h"] < 1.9 else [o["h"], o["peak"]],
            read=[["Peak at the sensors (CFD)", f"{o['peak']:.1f}%"], ["Formula, from the leak", f"{o['height']:.1f}%" if o["h"] < 1.9 else "does not apply"], ["Formula, leak at the floor", f"{o['floor']:.1f}%"], ["Average in the enclosure", f"{o['vol_mean']:.1f}%"]]))
    hs = np.linspace(0, 1.68, 40); fl = hand.layer(70, "H2", 0)[0]
    D = dict(cases=cs, palette=[[250, 252, 254], [254, 236, 190], [253, 190, 110], [240, 110, 60], [150, 15, 40]], streaks=190, vmin=.02, life=4, trail=8, speed=26, ink="#23395D", smooth=1, cols=3, all=dict(title="One leak, three heights", note="Same leak rate and vents. Only the height of the leak changes.", read=[[c["short"], c["sum"].replace("sensors ", "")] for c in cs]),
        chart=dict(x=dict(min=0, max=2.1, ticks=[0, .5, 1, 1.5, 2], name="Height of the leak (m)"), y=dict(min=0, max=30, ticks=[0, 4, 10, 20, 30], name="Hydrogen (vol%)"), lines=[dict(c="#0B6FA4", p=[[float(h), hand.layer(70, "H2", h)[0]] for h in hs if hand.layer(70, "H2", h)[0] < 30]), dict(c="#718096", d="2 4", p=[[0, fl], [2.1, fl]]), dict(c="#C53030", d="7 4", p=[[0, 4], [2.1, 4]])], pts=[], legend=[dict(k="line", c="#0B6FA4", t="Formula, from the leak"), dict(k="line", c="#718096", d="2 4", t="Formula, floor"), dict(k="line", c="#C53030", d="7 4", t="4%, flammable limit"), dict(k="dot", c="#E07A3A", t="CFD, sensor positions")]))
    write("hle58", D, "Solved hydrogen concentration and flow on the plane through the leak", "Colour: hydrogen, vol%, logarithmic. Streaks move with the solved flow; high speeds near the leak are compressed.", "0.1%", "30%", 660, 640)

def bbl59():
    r = R("bubblecol"); C = r["cases"]; E = {float(k): v for k, v in r["exp"].items()}; cs = []
    for n, tab, note in (("n4_U03", "0.03 m/s", "Bubbles are spread evenly and the liquid turns slowly. A one-line force balance gives the same holdup."), ("n4_U09", "0.09 m/s", "With single-bubble drag, the CFD holdup at this gas rate is twice the measured value."), ("n4_U16", "0.16 m/s", "Gas gathers in the middle, lifts the liquid, and leaves sooner."), ("n4_U35", "0.35 m/s", "Strong circulation. The froth stands more than a metre above the resting level.")):
        o = C[n]; d = f"{M}/bubblecol/cases/{n}"; m = F.Mesh(d); al, _ = F.read_field(d, "40", "alpha.air", m); U, _ = F.read_field(d, "40", "U.air", m); s = (m.C[:, 2] > 0) & (m.C[:, 2] < o["dx"]); x, y = m.C[s, 0], m.C[s, 1]; X, Y = np.unique(np.round(x, 5)), np.unique(np.round(y, 5)); keep = Y < 3.0; i, j = np.searchsorted(X, np.round(x, 5)), np.searchsorted(Y, np.round(y, 5)); G = np.full((len(Y), len(X)), np.nan); u, v = G.copy(), G.copy(); G[j, i] = al[s]; u[j, i] = U[s, 0]; v[j, i] = U[s, 1]
        top = np.maximum.accumulate((np.nanmean(G, 1) > .6) & (Y > 1.6)); f = np.where(top[:, None] | np.isnan(G), -2, np.clip(G / .6 * 100, 0, 100))[keep][::-1]; u, v = np.nan_to_num(u)[keep][::-1], np.nan_to_num(v)[keep][::-1]; ny, nx = f.shape; dy = Y[1] - Y[0]; asp = dy / o["dx"]; yr = ny - 1.6 / dy
        ln = [dict(c="#0B2A5A", w=3, p=[[0, 0], [0, ny], [nx, ny], [nx, 0]]), dict(c="#E07A3A", w=1.8, d=[7, 5], p=[[0, yr], [nx, yr]])]
        cs.append(dict(tab=tab, short=tab, sum=f"holdup {100*o['holdup']:.0f}%", title=f"Gas velocity {tab}", note=note, nx=nx, ny=ny, asp=round(asp, 4), f=ints(f), u=[round(float(q) / o["dx"], 1) for q in u.ravel()], v=[round(-float(q) / dy, 1) for q in v.ravel()], src=[0, ny - 3, nx, ny], srcp=.12, lines=ln, at=[o["U"], 100 * o["holdup"]],
            read=[["Holdup, CFD (n = 4)", f"{100*o['holdup']:.1f}%"], ["Measured", f"{100*o['exp']:.1f}%"], ["Froth level", f"{o['Hd']:.2f} m"], ["Peak liquid velocity", f"{o['u_max']:.2f} m/s"]]))
    n0 = [[o["U"], 100 * o["holdup"]] for k, o in C.items() if o["n"] == 0 and not o.get("overflow") and o["d"] == .0065]
    D = dict(cases=cs, palette=[[240, 246, 251], [170, 206, 230], [100, 160, 205], [40, 105, 165], [8, 48, 107]], streaks=150, vmin=.02, life=5, trail=2, speed=.45, ink="#0B2A5A", bubbles=1, smooth=1, cols=4, all=dict(title="Four gas velocities, one column", note="The orange line is the level at rest, 1.6 m.", read=[[c["short"], c["sum"]] for c in cs]),
        chart=dict(x=dict(min=0, max=.37, ticks=[0, .1, .2, .3], name="Superficial gas velocity (m/s)"), y=dict(min=0, max=50, ticks=[0, 10, 20, 30, 40, 50], name="Gas holdup (%)"), lines=[dict(c="#0B2A5A", p=[[u, 100 * v] for u, v in E.items()]), dict(c="#718096", d="5 4", p=n0)], pts=[dict(c="#0B2A5A", sq=1, p=[[u, 100 * v] for u, v in E.items()]), dict(c="#718096", p=n0)], legend=[dict(k="sq", c="#0B2A5A", t="Measured"), dict(k="dot", c="#E07A3A", t="CFD, crowding (n = 4)"), dict(k="dot", c="#718096", t="CFD, single-bubble drag")]))
    write("bbl59", D, "Solved bubble column on a plane through the axis, with bubbles rising", "Colour: gas, vol%. Bubbles are carried by the solved gas velocity of one instant (40 s), held fixed and slowed down.", "0%", "60%", 660, 620)
if __name__ == "__main__":
    for q in (sys.argv[1:] or ["pkb57", "hle58", "bbl59"]): globals()[q]()
