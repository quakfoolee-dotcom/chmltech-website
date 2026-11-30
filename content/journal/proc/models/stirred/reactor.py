"""Reactor R-101 and its three impellers, for the stirred-reactor CFD paper (Chmltech Online Journal, Vol. 106, Issue 24).

The vessel, liquid, impeller diameter and speed are imported from the agitator post (equipment sizing series, Part 7),
content/articles/sizing_agitator_article.py, so the paper and the post describe the same reactor. Choices the post does
not make (clearance, blade proportions, shaft size, sector and blade positions) are set here and stated in the paper.
"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "articles"))
sys.path.insert(0, ART)
try:
    import sizing_agitator_article as AG  # noqa: E402  (computes the post's numbers on import; prints nothing)
except ImportError:                      # standalone copy (model zip): the same values, frozen from the post
    import types
    AG = types.SimpleNamespace(**json.load(open(os.path.join(HERE, "post_values.json"))))

# ---- from the agitator post -------------------------------------------------------------
T = AG.T_D                 # tank diameter, m (10 m3 batch, liquid depth = diameter, flat bottom)
H = T                      # liquid depth, m
D = AG.D_I                 # impeller diameter, m
RHO, MU = AG.RHO, AG.MU    # kg/m3, Pa.s
NU = MU / RHO
N = AG.N                   # rev/s (84 rpm)
RPM = AG.RPM
OMEGA = 2 * math.pi * N    # rad/s
V_BATCH = AG.V_B           # m3
POST_IMP = {name: (np_, nq) for name, np_, nq in AG.IMP}   # the post's power and flow numbers
POST_BASE = AG.BASE        # the post's base case (pitched blade turbine at 84 rpm)
POST_ROWS = AG.ROWS        # the post's equal-power comparison
RE = RHO * N * D ** 2 / MU

# ---- choices made here (stated in the paper) ------------------------------------------
C = T / 3                  # impeller clearance off the bottom (to the disc / blade mid-height), standard C = T/3
B = T / 12                 # baffle width (the post: four baffles, a twelfth of the diameter); flush with the wall, zero thickness
R = T / 2
R_SHAFT = 0.045            # shaft radius, m (90 mm shaft)

# Rushton disc turbine: standard proportions (disc 3D/4, blade length D/4, blade height D/5), six blades, zero thickness
RT = dict(nb=6, disc_r=0.75 * D / 2, blade_r0=D / 2 - D / 4, blade_r1=D / 2, w=D / 5)
# Pitched blade turbine: four flat blades at 45 deg, blade width D/5 along the blade, down-pumping, root at r = 0.09 m
PBT = dict(nb=4, angle=45.0, w=D / 5, r0=0.09, r1=D / 2)
# Generic hydrofoil: four twisted flat blades of constant geometric pitch (tip angle 20 deg), tapered chord, down-pumping.
# Four blades, not the three of a Lightnin A310, so that the impeller and the four baffles share a 90 deg period.
HF = dict(nb=4, tip_angle=20.0, r0=0.09, r1=D / 2, c0=0.16, c1=0.10)
HF["pitch"] = 2 * math.pi * HF["r1"] * math.tan(math.radians(HF["tip_angle"]))   # m per turn

# Periodic sectors: the smallest angle that holds a whole number of blades and of baffles.
#   Rushton: 6 blades, 4 baffles -> 180 deg; pitched blade and hydrofoil: 4 and 4 -> 90 deg.
SECTOR = {"rushton": 180.0, "pbt": 90.0, "hydrofoil": 90.0}
# Blade centre angles and baffle angles inside each sector (deg). Frozen-rotor position: stated in the paper.
BLADES = {"rushton": [30.0, 90.0, 150.0], "pbt": [45.0], "hydrofoil": [45.0]}
BAFFLES = {"rushton": [45.0, 135.0], "pbt": [22.5], "hydrofoil": [22.5]}

# MRF zone: cylinder around the impeller, halfway between blade tip and baffle edge in radius
MRF_R = 0.5 * (D / 2 + (R - B))
MRF_Z = (C - 0.26, C + 0.26)

NAMES = {"rushton": "Rushton turbine", "pbt": "Pitched blade turbine", "hydrofoil": "Hydrofoil"}


def summary():
    return dict(T=T, H=H, D=D, C=C, B=B, R_shaft=R_SHAFT, rho=RHO, mu=MU, N=N, rpm=RPM, omega=OMEGA, Re=RE,
                D_over_T=D / T, C_over_T=C / T, tip_speed=math.pi * D * N, V=V_BATCH,
                mrf_r=MRF_R, mrf_z=list(MRF_Z), sector=SECTOR, blades=BLADES, baffles=BAFFLES,
                rushton=RT, pbt=PBT, hydrofoil=HF, post_imp=POST_IMP,
                post_base=dict(p_kW=POST_BASE["p"], q=POST_BASE["q"], blend=POST_BASE["blend"]))


if __name__ == "__main__":
    import json
    print(json.dumps(summary(), indent=1, default=float))


def freeze():
    """Write post_values.json, the post's values this model imports, for the standalone model zip."""
    keys = ("T_D", "D_I", "RHO", "MU", "N", "RPM", "V_B", "IMP", "BASE", "ROWS")
    json.dump({k: getattr(AG, k) for k in keys}, open(os.path.join(HERE, "post_values.json"), "w"), indent=1, default=float)
