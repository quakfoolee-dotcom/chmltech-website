"""The learned policy (a small network that scores grasps) and the rule-based one (threshold and match a template). Issue 61."""
import numpy as np, jax, jax.numpy as jnp
from functools import partial
from pickcell import *
CROP, NA = 40, 18; ANG = np.arange(NA) * np.pi / NA; mm = FIELD / PX
def norm(im): im = np.asarray(im, np.float32); m = im.mean((-1, -2), keepdims=True); return (im - m) / (im.std((-1, -2), keepdims=True) + .02)
def rc(x, y): return PX / 2 - .5 - y / mm, PX / 2 - .5 + x / mm            # metres to picture row, column (x right, y up)
@partial(jax.jit, static_argnums=4)
def warp(im, r0, c0, a, n):                                                # n x n window centred on (r0, c0) turned by a, same 2 mm pixels
    k = jnp.arange(n) - (n - 1) / 2; v, u = jnp.meshgrid(k, k, indexing="ij"); x = jnp.cos(a) * u + jnp.sin(a) * v; y = jnp.sin(a) * u - jnp.cos(a) * v
    return jax.scipy.ndimage.map_coordinates(im, [r0 - y, c0 + x], order=1, mode="nearest")
crops = jax.jit(jax.vmap(lambda im, r, c, a: warp(im, r, c, a, CROP)))
SH = [(5, 1, 16), (3, 16, 24), (3, 24, 32), (3, 32, 32), (3, 32, 32), (6, 32, 48), (1, 48, 1)]; ST = [(2, 1), (1, 1), (1, 1), (1, 2), (1, 2), (1, 1), (1, 1)]
def init(key):
    ks = jax.random.split(key, len(SH)); return [(jax.random.normal(k, (w, w, i, o)) * np.sqrt(2 / (w * w * i)), jnp.zeros(o)) for k, (w, i, o) in zip(ks, SH)]
def net(p, x):                                                             # x: batch, height, width -> score map
    x = x[..., None]
    for i, ((w, b), (s, d)) in enumerate(zip(p, ST)):
        x = jax.lax.conv_general_dilated(x, w, (s, s), "VALID", rhs_dilation=(d, d), dimension_numbers=("NHWC", "HWIO", "NHWC")) + b
        if i < len(SH) - 1: x = jax.nn.relu(x)
    return x[..., 0]
def loss(p, x, y): z = net(p, x)[:, 0, 0]; return jnp.mean(jnp.maximum(z, 0) - z * y + jnp.log1p(jnp.exp(-jnp.abs(z)))) + 1e-5 * sum(jnp.sum(w ** 2) for w, _ in p)
@jax.jit
def step(p, m, v, t, lr, x, y):
    g = jax.grad(loss)(p, x, y); m = jax.tree.map(lambda a, b: .9 * a + .1 * b, m, g); v = jax.tree.map(lambda a, b: .999 * a + .001 * b * b, v, g)
    return jax.tree.map(lambda a, b, c: a - lr * (b / (1 - .9 ** t)) / (jnp.sqrt(c / (1 - .999 ** t)) + 1e-8), p, m, v), m, v
def cut(D, i, r):                                                          # training windows; a finger swap (half turn) is the same grasp
    im = D["im"][D["k"][i]]; g = D["g"][i]; a = g[:, 2] + np.pi * r.integers(0, 2, len(i)); R, C = rc(g[:, 0], g[:, 1]); return crops(im, R, C, a), jnp.asarray(D["y"][i], jnp.float32)
def fit(p, D, r, steps, lr=1e-3, D2=None, bs=128):                         # D2: site trials, half of every batch
    z = jax.tree.map(jnp.zeros_like, p); m, v = z, z
    for t in range(1, steps + 1):
        if D2 is None: x, y = cut(D, r.integers(0, len(D["y"]), bs), r)
        elif D is None: x, y = cut(D2, r.integers(0, len(D2["y"]), bs), r)
        else: a, b = cut(D, r.integers(0, len(D["y"]), bs // 2), r), cut(D2, r.integers(0, len(D2["y"]), bs // 2), r); x, y = jnp.concatenate([a[0], b[0]]), jnp.concatenate([a[1], b[1]])
        p, m, v = step(p, m, v, t, lr * .5 * (1 + np.cos(np.pi * t / steps)) + 1e-5, x, y)
    return p
NF = CROP + 2 * 20                                                         # 21 x 21 places, 4 mm apart
@jax.jit
def scores(p, im): return net(p, jax.vmap(lambda a: warp(im, PX / 2 - .5, PX / 2 - .5, a, NF))(jnp.asarray(ANG)))
def choose(p, im):                                                         # best grasp and how sure the network is
    s = np.asarray(scores(p, norm(im))); k, i, j = np.unravel_index(s.argmax(), s.shape); u, v = (j - 10) * 2 * mm, (i - 10) * 2 * mm; a = ANG[k]
    return u * np.cos(a) + v * np.sin(a), u * np.sin(a) - v * np.cos(a), a, float(1 / (1 + np.exp(-s[k, i, j])))
# ---- the rule: split the picture at Otsu's threshold, slide the bracket's outline over it, use the taught grasp
_T = np.arange(72) * np.pi / 36; _k = (np.arange(PX) - PX / 2 + .5) * mm; _X, _Y = np.meshgrid(_k, -_k)
def outline(a): x, y = np.cos(a) * _X + np.sin(a) * _Y, -np.sin(a) * _X + np.cos(a) * _Y; return ((np.abs(x - A[0]) < A[2]) & (np.abs(y - A[1]) < A[3])) | ((np.abs(x - B[0]) < B[2]) & (np.abs(y - B[1]) < B[3]))
_K = np.array([np.where(o := outline(a), 1., 0) - .5 * (np.pad(o, 3)[6:, 3:-3] | np.pad(o, 3)[:-6, 3:-3] | np.pad(o, 3)[3:-3, 6:] | np.pad(o, 3)[3:-3, :-6]) * ~o for a in _T]); _F = np.conj(np.fft.rfft2(_K, (160, 160)))
def otsu(im): h, e = np.histogram(im, 128); c = (e[1:] + e[:-1]) / 2; w = h.cumsum(); m = (h * c).cumsum(); t = m[-1] / w[-1]; b = (t * w - m) ** 2 / (w * (w[-1] - w) + 1e-9); return c[b[:-1].argmax()]
def rule(im):
    b = (im > otsu(im)).astype(float) - .0; q = np.fft.irfft2(np.fft.rfft2(b, (160, 160)) * _F, (160, 160)); n, i, j = np.unravel_index(q.argmax(), q.shape); i, j = [(t + 80) % 160 - 80 for t in (i, j)]
    c = Scene(x=j * mm, y=-i * mm, yaw=_T[n]); return (*world(c, *TAUGHT), c.yaw, 1.)
def grasps(r, c, n):                                                       # practice grasps: half anywhere on or near the part, half near sensible ones
    o = []
    for _ in range(n):
        if r.random() < .5: o.append((c.x + r.uniform(-.04, .04), c.y + r.uniform(-.04, .04), r.uniform(0, np.pi)))
        else: q, a = ((A[0] + r.uniform(-.02, .03), A[1]), 0) if r.random() < .65 else ((B[0], B[1] + r.uniform(-.005, .015)), np.pi / 2); x, y = world(c, *q); o.append((x + r.normal(0, .006), y + r.normal(0, .006), (c.yaw + a + r.normal(0, .2)) % np.pi))
    return o
