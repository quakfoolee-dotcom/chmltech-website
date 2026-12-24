"""Does the place of grip explain the gap? The site test again, with every network allowed to choose only grasps within 7 mm and 17 degrees of the moved grip on any of the brackets in the scene.
Then friction 0.19 again with lift and swing four times slower.  Writes out/limited.json."""
import json
from run import *
r = np.random.default_rng([99, len(CONDS) - 1]); c = Cell(); nets = {f"{a}_{s}": get(a, s) for a in ("clean", "looks", "mech", "informed") for s in SEEDS}; NEW = (A[0] - .006, A[1]); H = {k: [] for k in nets}
U, V = np.meshgrid((np.arange(21) - 10) * 2 * mm, (np.arange(21) - 10) * 2 * mm); a = ANG[:, None, None]; GX, GY = U * np.cos(a) + V * np.sin(a), U * np.sin(a) - V * np.cos(a)
for n in range(600):
    s = site(r); im = norm(c.picture(s, r)); ok = np.zeros(GX.shape, bool)
    for q in [(s.x, s.y, s.yaw)] + list(s.near):
        x, y = world(Scene(*q), *NEW); da = (a - q[2] + np.pi / 2) % np.pi - np.pi / 2; ok |= (np.hypot(GX - x, GY - y) < .007) & (abs(da) < .3)
    for k, p in nets.items():
        z = np.where(ok, np.asarray(scores(p, im)), -1e9); i = np.unravel_index(z.argmax(), z.shape); H[k].append(int(c.grasp(s, GX[i], GY[i], ANG[i[0]])))
R = {"H": H}; print({a: round(float(np.mean([H[f"{a}_{s}"] for s in SEEDS])), 3) for a in ARMS}, flush=True)
r = np.random.default_rng(95); S = [shifted("Oily parts", 2)(r) for _ in range(100)]; ims = [c.picture(s, r) for s in S]
for slow in (1, 2, 4): R[f"slow{slow}"] = dict(pose=[int(c.grasp(s, *world(s, *NEW), s.yaw, slow)) for s in S], mech=[int(c.grasp(s, *choose(nets["mech_0"], im)[:3], slow)) for s, im in zip(S, ims)]); print(slow, {k: np.mean(v) for k, v in R[f"slow{slow}"].items()}, flush=True)
json.dump(R, open("out/limited.json", "w"))
