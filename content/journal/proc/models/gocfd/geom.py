"""Vessel and anchor geometry, operating cases. Anchor: two flat arms in the radial planes theta = 0 and 180 deg
(width 0.08T, inner edge 0.37T, outer edge 0.45T), joined by a bottom bar from the shaft to 0.45T, height 0.08T,
clearance 0.05T above the flat bottom. Unbaffled cylindrical vessel, flat bottom, flat free surface (slip).
Lab vessel: 1.2 L calorimeter-like, T = 0.10 m, filled with the ~255 mL of Lakhe et al. 2020 (H = 32.5 mm).
Scale-up family: H/T = 1, working volumes 10, 100, 1000 L, same anchor proportions, constant tip speed."""
import math

RHO = 1835.0                     # slurry density ~ 96 % acid (kg/m3)
TIP_SPEED_SCALE = math.pi * 0.09 * 200 / 60   # m/s: Lakhe's anchor (D = 0.09 m) at 200 rpm, kept on scale-up


def vessel(name):
    if name == "lab":
        T = 0.10; H = 255e-6 / (math.pi * T**2 / 4); arm_top = H
    else:
        V = {"v05": 0.00051, "v10": 0.010, "v100": 0.100, "v1000": 1.0}[name]
        T = (4 * V / math.pi) ** (1 / 3); H = T; arm_top = H
    g = dict(name=name, T=T, R=T / 2, H=H, r_shaft=0.05 * T, arm_r0=0.37 * T, arm_r1=0.45 * T,
             bar_z0=0.05 * T, bar_z1=0.13 * T, arm_z1=arm_top, D=0.90 * T)
    g["V"] = math.pi * (g["R"]**2 - g["r_shaft"]**2) * H
    g["A_jacket"] = math.pi * T * H + math.pi * g["R"]**2          # side + bottom wetted
    return g


def speed_rpm(name, rpm=None):
    if name == "lab": return rpm
    g = vessel(name); return TIP_SPEED_SCALE / (math.pi * g["D"]) * 60


def reynolds(name, rpm, mu):
    g = vessel(name); N = rpm / 60
    return RHO * N * g["D"] ** 2 / mu


if __name__ == "__main__":
    for v in ("lab", "v10", "v100", "v1000"):
        g = vessel(v)
        rpms = (100, 150, 200) if v == "lab" else (speed_rpm(v),)
        for r in rpms:
            print(v, f"T={g['T']:.4f} H={g['H']:.4f} V={g['V']*1e3:.2f} L rpm={r:.1f}",
                  " Re50=%.0f Re200=%.0f" % (reynolds(v, r, 0.05), reynolds(v, r, 0.2)))
