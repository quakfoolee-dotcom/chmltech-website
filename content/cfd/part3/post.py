"""CFD series Part 3: read the solved cavity cases, compute the mesh study, write the browser data.

Reads content/cfd/part3/cases/<name>/ (points and U at the converged iteration) and runs.json.
Writes content/cfd/part3/results.json (every number the article quotes) and assets/data/cfd/part3/<name>.json
(mesh lines and the velocity field, int16 base64, for assets/js/cfd3.js) plus assets/data/cfd/part3/study.json.

Usage:  python3 content/cfd/part3/post.py
"""
import base64, json, math, os, re, struct

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CASES = os.path.join(HERE, "cases")
OUT = os.path.join(ROOT, "assets", "data", "cfd", "part3")
os.makedirs(OUT, exist_ok=True)

# Botella & Peyret (1998), Computers & Fluids 27(4), 421-433, as tabulated by Marchi et al. (2009), J. Braz. Soc. Mech. Sci. Eng. 31(3)
REF = {"umin": (-0.3885698, 0.1717), "vmax": (0.3769447, 0.1578), "vmin": (-0.5270771, 0.9092)}
# Ghia, Ghia & Shin (1982), J. Comput. Phys. 48, 387-411, Table I, Re = 1000 (129 x 129 grid)
GHIA_REF = {"umin": (-0.38289, 0.1719), "vmax": (0.37095, 0.1563), "vmin": (-0.51550, 0.9063)}
GHIA_U = [(1.0000, 1.00000), (0.9766, 0.65928), (0.9688, 0.57492), (0.9609, 0.51117), (0.9531, 0.46604), (0.8516, 0.33304),
          (0.7344, 0.18719), (0.6172, 0.05702), (0.5000, -0.06080), (0.4531, -0.10648), (0.2813, -0.27805), (0.1719, -0.38289),
          (0.1016, -0.29730), (0.0703, -0.22220), (0.0625, -0.20196), (0.0547, -0.18109), (0.0000, 0.00000)]
UNIFORM = ["u20", "u40", "u80", "u160"]
GRADED = ["g40w", "g40c"]


def latest(d):
    return max((x for x in os.listdir(d) if re.fullmatch(r"\d+", x) and x != "0"), key=int)


def read_list(path):
    s = open(path).read()
    m = re.search(r"internalField\s+nonuniform\s+List<vector>\s*\n?(\d+)\s*\(", s)
    if m:
        n = int(m.group(1)); body = s[m.end():]
    else:                                      # points file
        m = re.search(r"\n(\d+)\s*\n\(", s); n = int(m.group(1)); body = s[m.end():]
    vals = re.findall(r"\(([-0-9.e+]+) ([-0-9.e+]+) ([-0-9.e+]+)\)", body)[:n]
    return [(float(a), float(b), float(c)) for a, b, c in vals]


def load(name):
    d = os.path.join(CASES, name)
    pts = read_list(os.path.join(d, "constant", "polyMesh", "points"))
    xs = sorted({round(p[0], 12) for p in pts}); ys = sorted({round(p[1], 12) for p in pts})
    U = read_list(os.path.join(d, latest(d), "U"))
    nx, ny = len(xs) - 1, len(ys) - 1
    assert len(U) == nx * ny
    u = [[U[j * nx + i][0] for i in range(nx)] for j in range(ny)]
    v = [[U[j * nx + i][1] for i in range(nx)] for j in range(ny)]
    xc = [(xs[i] + xs[i + 1]) / 2 for i in range(nx)]; yc = [(ys[j] + ys[j + 1]) / 2 for j in range(ny)]
    return dict(xs=xs, ys=ys, xc=xc, yc=yc, u=u, v=v, nx=nx, ny=ny)


def centre_cols(c, along):
    """Values on x = 0.5 (along='y': u(y)) or y = 0.5 (along='x': v(x)), by linear interpolation between the two cells either side."""
    if along == "y":
        k = max(i for i in range(c["nx"]) if c["xc"][i] < 0.5); a, b = c["xc"][k], c["xc"][k + 1]; w = (0.5 - a) / (b - a)
        return c["yc"], [c["u"][j][k] * (1 - w) + c["u"][j][k + 1] * w for j in range(c["ny"])]
    k = max(j for j in range(c["ny"]) if c["yc"][j] < 0.5); a, b = c["yc"][k], c["yc"][k + 1]; w = (0.5 - a) / (b - a)
    return c["xc"], [c["v"][k][i] * (1 - w) + c["v"][k + 1][i] * w for i in range(c["nx"])]


def extremum(s, f, kind):
    """Parabola through the extreme sample and its two neighbours (non-uniform spacing allowed)."""
    i = (min if kind == "min" else max)(range(len(f)), key=lambda k: f[k])
    i = min(max(i, 1), len(f) - 2)
    (x0, x1, x2), (y0, y1, y2) = s[i - 1:i + 2], f[i - 1:i + 2]
    d = (x0 - x1) * (x0 - x2) * (x1 - x2)
    A = (x2 * (y1 - y0) + x1 * (y0 - y2) + x0 * (y2 - y1)) / d
    B = (x2 * x2 * (y0 - y1) + x1 * x1 * (y2 - y0) + x0 * x0 * (y1 - y2)) / d
    C = (x1 * x2 * (x1 - x2) * y0 + x2 * x0 * (x2 - x0) * y1 + x0 * x1 * (x0 - x1) * y2) / d
    xv = -B / (2 * A)
    return A * xv * xv + B * xv + C, xv


def interp(s, f, x):
    for k in range(len(s) - 1):
        if s[k] <= x <= s[k + 1]:
            w = (x - s[k]) / (s[k + 1] - s[k]); return f[k] * (1 - w) + f[k + 1] * w
    # outside the cell centres: to the wall value
    return None


def gci(phi, r=2.0):
    """Celik et al. (2008) procedure for three meshes with a constant ratio r. phi = (fine, medium, coarse)."""
    f1, f2, f3 = phi
    e21, e32 = f2 - f1, f3 - f2
    p = math.log(abs(e32 / e21)) / math.log(r)
    ext = (r ** p * f1 - f2) / (r ** p - 1)
    ea = abs((f1 - f2) / f1)
    g = 1.25 * ea / (r ** p - 1)
    monotone = e21 * e32 > 0
    return dict(p=p, ext=ext, ea21=ea, gci_fine=g, gci_abs=g * abs(f1), monotone=monotone)


def b64i16(rows, scale=10000):
    flat = [max(-32767, min(32767, round(x * scale))) for row in rows for x in row]
    return base64.b64encode(struct.pack(f"<{len(flat)}h", *flat)).decode()


runs = json.load(open(os.path.join(HERE, "runs.json")))
# Run time = solver CPU time (OpenFOAM ExecutionTime, one core), read from the log or its kept excerpt. Wall-clock time is not used:
# the workspace is shared, so wall-clock includes waiting for other jobs and does not reproduce.
for name in runs:
    d = os.path.join(CASES, name)
    lg = os.path.join(d, "log.simpleFoam") if os.path.exists(os.path.join(d, "log.simpleFoam")) else os.path.join(d, "log.simpleFoam.excerpt")
    runs[name]["cpu_s"] = float(re.findall(r"ExecutionTime = ([0-9.e+-]+) s", open(lg).read())[-1])
    t = runs[name]["cpu_s"]
    runs[name]["cpu_txt"] = f"{t:.2f}" if t < 1 else f"{t:.1f}" if t < 10 else f"{t:.0f}"          # rounded once here; article and figure both use this text
json.dump(runs, open(os.path.join(HERE, "runs.json"), "w"), indent=1)
res = {"reference": {k: {"value": v[0], "at": v[1]} for k, v in REF.items()},
       "ghia": {k: {"value": v[0], "at": v[1]} for k, v in GHIA_REF.items()}, "meshes": {}}
prof = {}
for name in UNIFORM + GRADED:
    c = load(name)
    yc, uc = centre_cols(c, "y"); xc, vc = centre_cols(c, "x")
    umin = extremum(yc, uc, "min"); vmax = extremum(xc, vc, "max"); vmin = extremum(xc, vc, "min")
    m = dict(runs[name]); m.update(umin=umin[0], umin_at=umin[1], vmax=vmax[0], vmax_at=vmax[1], vmin=vmin[0], vmin_at=vmin[1])
    m["err_umin_pct"] = (umin[0] - REF["umin"][0]) / abs(REF["umin"][0]) * 100
    m["err_vmax_pct"] = (vmax[0] - REF["vmax"][0]) / abs(REF["vmax"][0]) * 100
    m["err_vmin_pct"] = (vmin[0] - REF["vmin"][0]) / abs(REF["vmin"][0]) * 100
    # RMS difference from Ghia's u profile at his interior points
    d = [interp(yc, uc, y) - g for y, g in GHIA_U if 0 < y < 1 and interp(yc, uc, y) is not None]
    m["ghia_rms_u"] = math.sqrt(sum(x * x for x in d) / len(d)); m["ghia_npts"] = len(d)
    m["dx_min"] = min(c["xs"][i + 1] - c["xs"][i] for i in range(c["nx"]))
    m["dx_max"] = max(c["xs"][i + 1] - c["xs"][i] for i in range(c["nx"]))
    res["meshes"][name] = m
    prof[name] = dict(y=[round(y, 5) for y in yc], u=[round(x, 5) for x in uc], x=[round(x, 5) for x in xc], v=[round(x, 5) for x in vc])
    json.dump(dict(name=name, label=m["label"], nx=c["nx"], ny=c["ny"], xs=[round(x, 6) for x in c["xs"]], ys=[round(y, 6) for y in c["ys"]],
                   u=b64i16(c["u"]), v=b64i16(c["v"]), scale=10000, cells=m["cells"], iterations=m["iterations"], cpu_s=m["cpu_s"], cpu_txt=m["cpu_txt"],
                   umin=round(umin[0], 5), umin_at=round(umin[1], 4), err_umin_pct=round(m["err_umin_pct"], 3)),
              open(os.path.join(OUT, name + ".json"), "w"), separators=(",", ":"))

# GCI on the three finest uniform meshes (160, 80, 40), and the coarse triplet (80, 40, 20) to show it is not yet asymptotic
for q in ("umin", "vmax", "vmin"):
    fine = [res["meshes"][n][q] for n in ("u160", "u80", "u40")]
    coarse = [res["meshes"][n][q] for n in ("u80", "u40", "u20")]
    g = gci(fine); g["err_ext_pct"] = (abs(g["ext"]) - abs(REF[q][0])) / abs(REF[q][0]) * 100     # magnitude, negative = too weak
    g["ref_inside_band"] = abs(REF[q][0] - fine[0]) <= g["gci_abs"]
    res.setdefault("gci", {})[q] = g
    res.setdefault("gci_coarse", {})[q] = gci(coarse)
res["time_ratio_160_80"] = runs["u160"]["cpu_s"] / runs["u80"]["cpu_s"]
res["per_iter_ratio_160_80"] = (runs["u160"]["cpu_s"] / runs["u160"]["iterations"]) / (runs["u80"]["cpu_s"] / runs["u80"]["iterations"])
res["iter_ratio_160_80"] = runs["u160"]["iterations"] / runs["u80"]["iterations"]
json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1)
json.dump(dict(reference=res["reference"], ghia_u=GHIA_U, profiles=prof,
               meshes={n: {k: (round(v, 6) if isinstance(v, float) else v) for k, v in res["meshes"][n].items() if k not in ("quality",)} for n in res["meshes"]},
               gci={q: {k: (round(v, 7) if isinstance(v, float) else v) for k, v in g.items()} for q, g in res["gci"].items()}),
          open(os.path.join(OUT, "study.json"), "w"), separators=(",", ":"))

for n in UNIFORM + GRADED:
    m = res["meshes"][n]
    print(f'{n:5s} cells={m["cells"]:6d} it={m["iterations"]:5d} cpu={m["cpu_s"]:7.2f}s  umin={m["umin"]:.5f}@{m["umin_at"]:.4f} ({m["err_umin_pct"]:+.2f}%)  '
          f'vmax={m["vmax"]:.5f} ({m["err_vmax_pct"]:+.2f}%)  vmin={m["vmin"]:.5f} ({m["err_vmin_pct"]:+.2f}%)  ghiaRMS={m["ghia_rms_u"]:.4f}')
for q, g in res["gci"].items():
    print(q, {k: (round(v, 6) if isinstance(v, float) else v) for k, v in g.items()})
for q, g in res["gci_coarse"].items():
    print("coarse", q, round(g["p"], 3), g["monotone"])
print({f: os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT)})
