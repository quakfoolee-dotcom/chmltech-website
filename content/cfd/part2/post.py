"""Reads a solved case (uniform two-block mesh), returns u, v, p arrays [ny][nx] and the separation/reattachment points."""
import re, sys, os, glob, json
import numpy as np

def last_time(case):
    ts = [d for d in os.listdir(case) if re.fullmatch(r"[0-9.e+-]+", d) and d != "0"]
    return max(ts, key=float)

def read_field(path):
    s = open(path).read()
    m = re.search(r"internalField\s+nonuniform\s+List<(\w+)>\s*(\d+)\s*\(", s)
    n = int(m.group(2)); body = s[m.end():]
    if m.group(1) == "vector":
        vals = re.findall(r"\(([^()]+)\)", body[: body.find("\n)")+2 ] if False else body)[:n]
        return np.array([[float(t) for t in v.split()] for v in vals])
    toks = body.split(None, n)[:n]
    return np.array([float(t) for t in toks])

def load(case, nx, nyh):
    t = last_time(case)
    U = read_field(f"{case}/{t}/U"); p = read_field(f"{case}/{t}/p")
    ny = 2 * nyh
    u = U[:, 0].reshape(ny, nx); v = U[:, 1].reshape(ny, nx); P = p.reshape(ny, nx)   # block 0 (lower) then block 1 (upper), x fastest
    x = (np.arange(nx) + 0.5) * 30.0 / nx; y = -0.5 + (np.arange(ny) + 0.5) * 1.0 / ny
    return t, x, y, u, v, P

def zero_cross(x, f):
    out = []
    for i in range(len(f) - 1):
        if f[i] == 0 or f[i] * f[i + 1] < 0:
            out.append(x[i] - f[i] * (x[i + 1] - x[i]) / (f[i + 1] - f[i]))
    return out

def wall_grad(u1, u2, h):
    """Second-order wall gradient du/dd at the wall: a quadratic through u = 0 at the wall and the two nearest cell
    centres (d = h/2 and 3h/2) gives du/dd = (9 u1 - u2) / (3 h)."""
    return (9 * u1 - u2) / (3 * h)

def points(x, u, h=None):
    """Separation and reattachment: zero crossings (linear interpolation between cell centres in x) of the
    second-order wall shear on the lower wall (rows 0, 1) and the upper wall (rows -1, -2)."""
    if h is None: h = 1.0 / u.shape[0]
    low = zero_cross(x, wall_grad(u[0], u[1], h)); up = zero_cross(x, wall_grad(u[-1], u[-2], h))
    return low, up

def points_first_cell(x, u):
    """The earlier, first-order reading (sign of u in the wall cell), kept for comparison."""
    return zero_cross(x, u[0]), zero_cross(x, u[-1])

if __name__ == "__main__":
    case, nx, nyh = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    t, x, y, u, v, P = load(case, nx, nyh)
    low, up = points(x, u)
    sp = np.hypot(u, v)
    print(json.dumps(dict(case=case, iters=t, low=[round(a, 3) for a in low], up=[round(a, 3) for a in up],
                          umax=round(float(sp.max()), 4), umin_u=round(float(u.min()), 4),
                          umin_loc=[round(float(x[np.unravel_index(u.argmin(), u.shape)[1]]), 3), round(float(y[np.unravel_index(u.argmin(), u.shape)[0]]), 3)],
                          dp=round(float(P[:, 0].mean() - P[:, -1].mean()), 5))))
