"""A pick cell in simulation: one steel L-bracket on a tray, a camera above, a two-finger gripper. MuJoCo does the pictures and the physics.
A trial: draw a scene (Scene), take a picture, choose a grasp (x, y, angle), run the grasp (close, lift, swing), report held or not.
Units: metres, newtons, seconds. Chmltech Online Journal, Vol. 106, Issue 61.
V2 (Dec 23 2026), after review: a pick counts as held when exactly one bracket comes up, whichever one it is (V1 wrongly failed clean picks of a neighbouring bracket); lift and swing can be slowed."""
import os
os.environ.setdefault("MUJOCO_GL", "egl")
import mujoco, numpy as np
from dataclasses import dataclass, replace

FIELD, PX = .16, 80                                    # the picture covers 160 x 160 mm in 80 x 80 pixels, 2 mm each
L1, L2, WD, HT = .070, .036, .016, .014                # long leg, short leg (beyond the corner), leg width, height
OPEN, FW = .030, .012                                  # widest opening between the fingers, finger width

@dataclass
class Scene:
    x: float = 0.; y: float = 0.; yaw: float = 0.      # where the bracket lies
    scale: float = 1.                                  # bracket size against drawing
    mu: float = .55; mass: float = 1.                  # friction finger-steel; mass against nominal
    force: float = 6.                                 # grip force per finger, N
    ox: float = 0.; oy: float = 0.; oa: float = 0.     # hand-eye error: where the hand goes minus where it was told, m and rad
    light: float = 1.; lx: float = .1; ly: float = .1; amb: float = .35; shadow: bool = False   # lamp strength, place, ambient share, cast shadows
    tray: float = .22; part: float = .62; spec: float = .2; tex: int = 0      # grey of tray and part, shine, 0 plain / 1.. textured tray
    cx: float = 0.; cy: float = 0.; ch: float = 0.; blur: float = 0.; noise: float = .01        # camera shift and height error, blur (pixels), noise
    near: tuple = ()                                   # other brackets: (x, y, yaw) each

def _xml(tex):
    leg = lambda n, c: f'<geom name="{n}a" type="box" size=".01 .01 .01" {c}/><geom name="{n}b" type="box" size=".01 .01 .01" {c}/>'
    pc = 'material="part" condim="4" friction=".55 .003 .0001" solref=".004 1" solimp=".95 .99 .001"'
    bodies = "".join(f'<body name="p{i}" pos="{.5 + i * .3} 0 .008"><freejoint name="j{i}"/>{leg(f"p{i}", pc)}</body>' for i in range(3))
    return f'''<mujoco><option timestep=".002" integrator="implicitfast" cone="elliptic" impratio="10" iterations="30"/><size memory="4M"/>
<visual><global offwidth="{PX * 2}" offheight="{PX * 2}"/><quality shadowsize="1024" offsamples="4"/><headlight ambient="0 0 0" diffuse="0 0 0" specular="0 0 0"/></visual>
<asset><texture name="t" type="2d" builtin="flat" width="128" height="128" rgb1="1 1 1" rgb2="1 1 1"/><material name="tray" texture="t" texrepeat="1 1" rgba=".2 .2 .2 1" specular=".1"/><material name="part" rgba=".6 .6 .6 1" specular=".3" shininess=".5"/></asset>
<worldbody><light name="lamp" pos=".1 .1 .5" dir="0 0 -1" directional="false" cutoff="80" exponent="1"/>
<camera name="cam" pos="0 0 .5" fovy="{np.degrees(2 * np.arctan(FIELD / 2 / .5)):.4f}"/>
<geom name="tray" type="plane" size=".4 .4 .05" material="tray" friction=".3 .003 .0001" condim="4"/>{bodies}
<body name="hand" pos="0 0 0"><joint name="lift" type="slide" axis="0 0 1" damping="60"/><joint name="swing" type="slide" axis="1 0 0" damping="60"/><inertial pos="0 0 .1" mass="1" diaginertia=".001 .001 .001"/>
<body name="f1" pos="0 0 0"><joint name="g1" type="slide" axis="0 -1 0" damping="8" range="0 .016" limited="true"/><geom name="g1" type="box" size="{FW / 2} .004 .018" pos="0 {OPEN / 2 + .004} .02" mass=".08" condim="4" rgba=".1 .1 .1 1" solref=".004 1"/></body>
<body name="f2" pos="0 0 0"><joint name="g2" type="slide" axis="0 1 0" damping="8" range="0 .016" limited="true"/><geom name="g2" type="box" size="{FW / 2} .004 .018" pos="0 {-OPEN / 2 - .004} .02" mass=".08" condim="4" rgba=".1 .1 .1 1" solref=".004 1"/></body></body></worldbody>
<equality><joint joint1="g1" joint2="g2" solref=".004 1"/></equality>
<actuator><position name="lift" joint="lift" kp="4000"/><position name="swing" joint="swing" kp="4000"/><motor name="m1" joint="g1"/><motor name="m2" joint="g2"/></actuator></mujoco>'''

def corners(scale=1.):                                 # the two boxes of the bracket about its centre of mass (x, y, half-length, half-width)
    a, b, w = L1 * scale, L2 * scale, WD * scale; c1, c2 = np.array([0., 0.]), np.array([-a / 2 + w / 2, w / 2 + b / 2]); m1, m2 = a * w, b * w; g = (c1 * m1 + c2 * m2) / (m1 + m2)
    return (*(c1 - g), a / 2, w / 2), (*(c2 - g), w / 2, b / 2), m1 + m2

class Cell:
    def __init__(s):
        s.m = mujoco.MjModel.from_xml_string(_xml(0)); s.d = mujoco.MjData(s.m); s.r = None; m = s.m
        s.g = {n: m.geom(n).id for n in ("tray", "g1", "g2", "p0a", "p0b", "p1a", "p1b", "p2a", "p2b")}; s.b = {n: m.body(n).id for n in ("p0", "p1", "p2", "hand")}
        s.mp, s.mt, s.tx = m.material("part").id, m.material("tray").id, m.texture("t").id; s.t0 = m.tex_data.copy(); s.tex = {}
    def _texture(s, k):
        if k == 0: return s.t0
        if k not in s.tex:                             # scratches, stains and a printed grid: things no training scene has
            r = np.random.default_rng(k); n = 128; a = np.ones((n, n)); yy, xx = np.mgrid[:n, :n]
            for _ in range(6): a *= 1 - .45 * r.random() * np.exp(-(((xx - r.uniform(0, n)) ** 2 + (yy - r.uniform(0, n)) ** 2) / r.uniform(80, 900)))
            for _ in range(14): t = r.uniform(0, np.pi); c = r.uniform(0, n); d = np.abs((xx - n / 2) * np.sin(t) + (yy - n / 2) * np.cos(t) + n / 2 - c); a = np.where(d < .8, a * r.uniform(.5, 2.2), a)
            s.tex[k] = (np.clip(a, 0, 2) * 127).astype(np.uint8)[..., None].repeat(3, 2).ravel()
        return s.tex[k]
    def place(s, c):
        m, d = s.m, s.d; A, B, area = corners(c.scale); h = HT * c.scale
        pose = {}
        for i in range(3):
            for g, q in ((s.g[f"p{i}a"], A), (s.g[f"p{i}b"], B)): m.geom_size[g] = q[2], q[3], h / 2; m.geom_pos[g] = q[0], q[1], 0; m.geom_friction[g, 0] = c.mu; m.geom_rbound[g] = np.linalg.norm(m.geom_size[g])
            M = 7850 * area * h * c.mass; b = s.b[f"p{i}"]; m.body_mass[b] = M; I = M * np.array([.00025, .00055, .0008]) * c.scale ** 2; m.body_inertia[b] = I; m.body_ipos[b] = 0; m.body_iquat[b] = 1, 0, 0, 0
            x, y, a = (c.x, c.y, c.yaw) if i == 0 else c.near[i - 1] if i <= len(c.near) else (.6 + .2 * i, .3, 0.); pose[i] = x, y, h / 2 + .0002, np.cos(a / 2), 0, 0, np.sin(a / 2)
        for g in ("g1", "g2"): m.geom_friction[s.g[g], 0] = c.mu
        mujoco.mj_setConst(m, d); mujoco.mj_resetData(m, d)            # weights and inertias were changed: recompute what depends on them
        for i, q in pose.items(): d.qpos[7 * i:7 * i + 7] = q
        d.qpos[m.joint("lift").qposadr[0]] = .12
    def picture(s, c, rng):
        if s.r is None: s.r = mujoco.Renderer(s.m, PX * 2, PX * 2)
        m, d = s.m, s.d; s.place(c); m.tex_data[:] = s._texture(c.tex); mujoco.mjr_uploadTexture(m, s.r._mjr_context, s.tx) if c.tex != getattr(s, "_last", 0) else None; s._last = c.tex
        k = 2.0 if c.tex else 1.; m.mat_rgba[s.mt, :3] = min(1., c.tray * k); m.mat_rgba[s.mp, :3] = c.part; m.mat_specular[s.mp] = c.spec; m.light_pos[0] = c.lx, c.ly, .5; v = np.array([-c.lx, -c.ly, -.5]); m.light_dir[0] = v / np.linalg.norm(v)
        m.light_castshadow[0] = c.shadow; m.light_ambient[0] = c.light * c.amb; m.light_diffuse[0] = c.light * (1 - c.amb) * 1.1; m.light_specular[0] = c.light * .6; m.cam_pos[0] = c.cx, c.cy, .5 + c.ch
        m.geom_rgba[[s.g["g1"], s.g["g2"]], 3] = 0; mujoco.mj_forward(m, d); s.r.update_scene(d, "cam"); im = s.r.render()[..., 0].astype(np.float32) / 255; im = im.reshape(PX, 2, PX, 2).mean((1, 3))
        if c.blur > 0: from scipy.ndimage import gaussian_filter; im = gaussian_filter(im, c.blur)
        return np.clip(im + rng.normal(0, c.noise, im.shape), 0, 1).astype(np.float32)
    def grasp(s, c, x, y, a, slow=1):                          # a: direction along the fingers' width; they close at right angles to it
        m, d = s.m, s.d; s.place(c); x, y, a = x + c.ox, y + c.oy, a + c.oa; b = s.b["hand"]; m.body_pos[b] = x, y, 0; m.body_quat[b] = np.cos(a / 2), 0, 0, np.sin(a / 2)
        d.ctrl[:] = .12, 0, -2, -2; T = .002; run = lambda n: mujoco.mj_step(m, d, nstep=n)
        for z in np.linspace(.12, .0, 24): d.ctrl[0] = z; run(8)
        run(40)
        d.ctrl[2:] = c.force; run(150)
        for t in np.linspace(0, 1, 30): d.ctrl[0] = .05 * (1 - np.cos(np.pi * t)); run(7 * slow)
        for t in np.linspace(0, 1, 45): d.ctrl[1] = .10 * np.sin(np.pi * t) ** 2; run(6 * slow)          # out 100 mm and back in 0.54 s
        run(40); off = [i for i in range(3) if d.qpos[7 * i + 2] > .05]                # brackets that came up: exactly one, high enough and level, is a good pick
        if len(off) != 1: return False
        q = d.qpos[7 * off[0]:7 * off[0] + 7]; return bool(q[2] > .07 and 1 - 2 * (q[4] ** 2 + q[5] ** 2) > .85)
def draw_pose(r, lim=.028): return dict(x=r.uniform(-lim, lim), y=r.uniform(-lim, lim), yaw=r.uniform(-np.pi, np.pi))

A, B, _ = corners(); TAUGHT = (A[0] + .006, A[1])                 # taught grasp: on the long leg, near its middle, clear of the corner
def world(c, px, py): return c.x + np.cos(c.yaw) * px - np.sin(c.yaw) * py, c.y + np.sin(c.yaw) * px + np.cos(c.yaw) * py
def lamp(r, d): a = r.uniform(-np.pi, np.pi); return dict(lx=d * np.cos(a), ly=d * np.sin(a))
def shift(r, d): a = r.uniform(-np.pi, np.pi); return dict(cx=d * np.cos(a), cy=d * np.sin(a))
def neighbours(r, c, n):                                          # other brackets lying close by, not touching
    out = []; P = lambda q: [np.array(world(Scene(*q), u, v)) for u, v in ((-.026, -.009), (-.01, -.009), (.01, -.009), (.026, -.009), (.043, -.009), (-.018, .01), (-.018, .034))]
    for _ in range(200):
        if len(out) == n: break
        a = r.uniform(-np.pi, np.pi); d = r.uniform(.045, .075); q = (c.x + d * np.cos(a), c.y + d * np.sin(a), r.uniform(-np.pi, np.pi)); near = min(np.linalg.norm(p - t) for o in [(c.x, c.y, c.yaw)] + out for t in P(o) for p in P(q))
        if near > .026: out.append(q)
    return tuple(out)
def clean(r): return Scene(**draw_pose(r))
def looks(r, c=None):                                             # randomize what the camera sees
    return replace(c or clean(r), light=r.uniform(.4, 1.4), **lamp(r, r.uniform(0, .25)), amb=r.uniform(.2, .5), shadow=bool(r.random() < .5), tray=r.uniform(.1, .45), part=r.uniform(.45, .8), spec=r.uniform(0, .8), noise=r.uniform(.005, .03))
def looks_mech(r, c=None):                                        # and what the hand feels: friction, size, force, camera error
    return replace(looks(r, c), mu=r.uniform(.15, .7), scale=r.uniform(.9, 1.1), force=r.uniform(5, 7), oa=np.radians(r.uniform(-4, 4)), ch=r.uniform(-.012, .012), **shift(r, r.uniform(0, .006)))
def informed(r):                                                  # and the two things a visit to the site would show: marks on the tray and neighbours
    c = looks_mech(r); return replace(c, tex=int(r.integers(1, 200)) if r.random() < .7 else 0, near=neighbours(r, c, int(r.integers(0, 3))), blur=r.uniform(0, 1))
def site(r):                                                      # the stand-in for reality: everything a little off at once, never used in training
    c = Scene(**draw_pose(r), light=r.uniform(.35, 1.3), **lamp(r, r.uniform(.1, .3)), amb=r.uniform(.15, .4), shadow=True, tray=r.uniform(.15, .32), part=r.uniform(.45, .75), spec=r.uniform(.2, 1), tex=int(r.integers(1000, 1012)),
              blur=.7, noise=.02, mu=r.uniform(.19, .4), scale=r.uniform(.96, 1.04), force=r.uniform(5, 6.5), oa=np.radians(r.normal(0, 2)), ch=r.uniform(-.008, .008), **shift(r, .003))
    return replace(c, near=neighbours(r, c, int(r.integers(0, 3))))
SHIFTS = {"Dim light": [lambda r, v=v: dict(light=v) for v in (.5, .25, .12)], "Low lamp with shadows": [lambda r, v=v: dict(shadow=True, amb=.2, **lamp(r, v)) for v in (.2, .35, .5)],
 "Pale tray": [lambda r, v=v: dict(tray=v) for v in (.35, .45, .55)], "Marked tray": [lambda r, v=v: dict(tex=int(r.integers(1000, 1012)), tray=v) for v in (.15, .22, .30)], "Neighbouring parts": [lambda r, v=v: dict(near=v) for v in (1, 2)],
 "Camera knocked": [lambda r, v=v: shift(r, v) for v in (.003, .006, .009)], "Oily parts": [lambda r, v=v: dict(mu=v) for v in (.25, .22, .19)], "Size off": [lambda r, v=v: dict(scale=v) for v in (.85, 1.1, 1.2)]}
LEVELS = {"Dim light": ("half", "a quarter", "an eighth"), "Low lamp with shadows": ("20 cm aside", "35 cm", "50 cm"), "Pale tray": ("grey 0.35", "0.45", "0.55"), "Marked tray": ("dark", "medium", "pale"), "Neighbouring parts": ("one", "two"),
 "Camera knocked": ("3 mm", "6 mm", "9 mm"), "Oily parts": ("friction 0.25", "0.22", "0.19"), "Size off": ("15% small", "10% large", "20% large")}
def shifted(name, level):
    def f(r):
        c = clean(r); k = SHIFTS[name][level](r)
        if "near" in k: k["near"] = neighbours(r, c, k["near"])
        return replace(c, **k)
    return f
