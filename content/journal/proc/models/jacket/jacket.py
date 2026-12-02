"""Reactor R-101 jacket inputs, chosen jacket geometry and the published correlations, for the jacket heat transfer
paper (Chmltech Online Journal, Vol. 106, Issue 26).

The vessel, duty, cooling-water flow and temperatures, the resistances and the jacket-side coefficients the post assumed
are imported from the reactor jacket post (equipment sizing series, Part 6), content/articles/sizing_jacket_article.py,
so the paper and the post describe the same reactor. The jacket hardware the post does not specify (gap, baffle pitch,
half-pipe size, dimple pattern) is chosen here so that each jacket carries the post's water flow at about the velocity
the post assumed, and is stated in the paper.
"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "articles"))
sys.path.insert(0, ART)
try:
    import sizing_jacket_article as JP  # noqa: E402  (computes the post's numbers on import; prints nothing)
    POST = dict(D_R=JP.D_R, A_J=JP.A_J, V_B=JP.V_B, T_B=JP.T_B, T_IN=JP.T_IN, T_OUT=JP.T_OUT, CP_W=JP.CP_W, LMTD=JP.LMTD,
                H_I=JP.H_I, WALL_T=JP.WALL_T, WALL_K=JP.WALL_K, R_WALL=JP.R_WALL, R_FOUL=JP.R_FOUL, W_FLOW=JP.W_FLOW,
                MCP=JP.MCP, Q_GEN=JP.Q_GEN, Q_RXN=JP.Q_RXN,
                JACKETS=[dict(name=n, hj=h, vel=v) for n, h, v in JP.JACKETS],
                ROWS=[{k: r[k] for k in ("name", "hj", "vel", "u", "q", "t", "out")} for r in JP.ROWS])
except ImportError:                      # standalone copy (model zip): the same values, frozen from the post
    POST = json.load(open(os.path.join(HERE, "post_values.json")))

# ---- from the jacket post ---------------------------------------------------------------
D_R = POST["D_R"]                  # vessel inside diameter, m (liquid depth = diameter)
A_J = POST["A_J"]                  # wetted wall area, m2
WALL_T, WALL_K = POST["WALL_T"], POST["WALL_K"]
D_O = D_R + 2 * WALL_T             # vessel outside diameter, m (the jacket sits on it)
H_WET = D_R                        # wetted height, m
Q_W = POST["W_FLOW"] / 3600        # cooling water, m3/s (13.98 m3/h in the post)
T_IN, T_OUT = POST["T_IN"], POST["T_OUT"]

# ---- water at the mean of the post's inlet and outlet temperatures (IAPWS-95) ---------------------------------------
T_MEAN = (T_IN + T_OUT) / 2
try:
    from iapws import IAPWS95
    _w = IAPWS95(T=273.15 + T_MEAN, P=0.3)
    WATER = dict(T=T_MEAN, rho=float(_w.rho), mu=float(_w.mu), k=float(_w.k), cp=float(_w.cp * 1000), Pr=float(_w.Prandt))
except ImportError:
    WATER = POST["WATER"]
WATER["nu"] = WATER["mu"] / WATER["rho"]
RHO, MU, KW, CPW, PR, NU = (WATER[k] for k in ("rho", "mu", "k", "cp", "Pr", "nu"))
PRT = 0.85                         # turbulent Prandtl number (Kays 1994)

# ---- jacket hardware chosen here (the post gives types, coefficients and velocities, not dimensions) ---------------
# Plain jacket with spiral baffle: 50 mm gap (the post says 50 to 100 mm); baffle pitch set for the post's 0.3 m/s.
PJ_GAP = 0.050
PJ_V_POST = POST["JACKETS"][0]["vel"]
PJ_PITCH = round(Q_W / (PJ_V_POST * PJ_GAP), 3)          # m between baffle turns (channel width)
PJ_BAFFLE_T = 0.006                                       # baffle plate thickness, m
# Half-pipe: 3 in. NPS split pipe, Sch 10S (OD 88.9 mm, wall 3.05 mm), single start, welded on the vessel.
HP_OD, HP_WALL = 0.0889, 0.00305
HP_ID = HP_OD - 2 * HP_WALL
HP_R = HP_ID / 2
HP_WELD_GAP = 0.010                                       # clear wall between neighbouring turns (weld and access), m
HP_PITCH = HP_OD + HP_WELD_GAP                            # axial pitch of the helix, m
HP_DC = D_O                                               # coil diameter: the half-pipe straddles the vessel's outer surface
# Dimple jacket: dimples on an equilateral triangle of 60 mm pitch, each welded to the vessel over a 15 mm circle,
# outer sheet 8 mm (mean) from the vessel, the jacket divided into serpentine zones that set the 0.9 m/s of the post.
DJ_PITCH, DJ_POST_D, DJ_GAP = 0.060, 0.015, 0.008
DJ_V_POST = POST["JACKETS"][1]["vel"]
DJ_ZONE_W = Q_W / (DJ_V_POST * DJ_GAP)                    # flow width of one serpentine pass, m


def geometry():
    """Flow areas, hydraulic diameters and velocities of the three jackets at the post's water flow."""
    g = {}
    # plain jacket, spiral baffle: rectangular channel gap x pitch, heated on the vessel side only
    a = PJ_GAP * PJ_PITCH
    g["plain"] = dict(gap=PJ_GAP, width=PJ_PITCH, area=a, v=Q_W / a, Dh=4 * a / (2 * (PJ_GAP + PJ_PITCH)),
                      heated_perimeter=PJ_PITCH, wetted_perimeter=2 * (PJ_GAP + PJ_PITCH),
                      covered=(PJ_PITCH) / (PJ_PITCH + PJ_BAFFLE_T))
    # half-pipe: half circle, heated across the flat (vessel) side only
    a = math.pi * HP_ID ** 2 / 8
    per = math.pi * HP_ID / 2 + HP_ID
    g["halfpipe"] = dict(ID=HP_ID, area=a, v=Q_W / a, Dh=4 * a / per, heated_perimeter=HP_ID, wetted_perimeter=per,
                         Dc=HP_DC, pitch=HP_PITCH, turns=H_WET / HP_PITCH, length=math.pi * HP_DC * H_WET / HP_PITCH,
                         covered=HP_ID / HP_PITCH)
    # dimple: channel of mean gap between vessel and sheet, superficial velocity in the gap
    g["dimple"] = dict(gap=DJ_GAP, pitch=DJ_PITCH, post_d=DJ_POST_D, zone_w=DJ_ZONE_W, area=DJ_ZONE_W * DJ_GAP,
                       v=DJ_V_POST, Dh=2 * DJ_GAP, heated_perimeter=DJ_ZONE_W,
                       covered=1 - (math.pi * DJ_POST_D ** 2 / 4) / (DJ_PITCH ** 2 * math.sqrt(3) / 2))
    for k, d in g.items():
        d["Re"] = RHO * d["v"] * d["Dh"] / MU
    return g


# ---- correlations ---------------------------------------------------------------------------------------------------
def f_petukhov(re):
    """Darcy friction factor of a smooth pipe, Petukhov's form used with the Gnielinski equation."""
    return (0.790 * math.log(re) - 1.64) ** -2


def nu_gnielinski(re, pr):
    f = f_petukhov(re)
    return (f / 8) * (re - 1000) * pr / (1 + 12.7 * math.sqrt(f / 8) * (pr ** (2 / 3) - 1))


def nu_dittus_boelter(re, pr, heating_fluid=True):
    return 0.023 * re ** 0.8 * pr ** (0.4 if heating_fluid else 0.3)


def curvature_factor(dh, dc):
    """Factor 1 + 3.5 D/Dc applied to straight-pipe coefficients for coils (Kern 1950)."""
    return 1 + 3.5 * dh / dc


def h_lehrer(m, d_tank, d_jacket, height, d_inlet, rho=RHO, mu=MU, cp=CPW, k=KW):
    """Lehrer (1970) for an unbaffled plain jacket with a tangential inlet (as implemented in Bell's ht library)."""
    delta = (d_jacket - d_tank) / 2
    q = m / rho
    pr = cp * mu / k
    vs = q / height / delta
    vo = q / (math.pi / 4 * d_inlet ** 2)
    vh = math.sqrt(vs * vo)
    dg = math.sqrt(8 / 3) * delta
    res = vh * dg * rho / mu
    nu = 0.03 * res ** 0.75 * pr / (1 + 1.74 * (pr - 1) / res ** 0.125)
    return dict(h=nu * k / dg, Re=res, vh=vh, dg=dg, Nu=nu)


def correlations():
    """Jacket-side h from the published correlations for each jacket, at the post's water flow."""
    g, c = geometry(), {}
    for key in ("plain", "halfpipe", "dimple"):
        d = g[key]
        nu_g, nu_db = nu_gnielinski(d["Re"], PR), nu_dittus_boelter(d["Re"], PR)
        row = dict(Re=d["Re"], Nu_gnielinski=nu_g, Nu_db=nu_db, h_gnielinski=nu_g * KW / d["Dh"], h_db=nu_db * KW / d["Dh"])
        if key == "halfpipe":
            cf = curvature_factor(d["Dh"], d["Dc"])
            row.update(curv=cf, h_db_curved=row["h_db"] * cf, h_gnielinski_curved=row["h_gnielinski"] * cf)
        if key == "plain":
            cf = curvature_factor(d["Dh"], D_O + PJ_GAP)
            row.update(curv=cf, h_db_curved=row["h_db"] * cf, h_gnielinski_curved=row["h_gnielinski"] * cf)
        c[key] = row
    # the same plain jacket without the spiral baffle, water entering through one 2 in. tangential nozzle (Lehrer)
    c["plain_unbaffled"] = h_lehrer(Q_W * RHO, D_O, D_O + 2 * PJ_GAP, H_WET, 0.0525)
    return c


def post_rows():
    return POST["ROWS"]


def u_of(hj, hi=POST["H_I"], r_wall=POST["R_WALL"], r_foul=POST["R_FOUL"]):
    return 1 / (1 / hi + r_wall + r_foul + 1 / hj)


def capacity(ua):
    """kW removed at the batch temperature with the post's water flow (the post's own formula)."""
    mcp = POST["MCP"]
    return mcp * (1 - math.exp(-ua / 1000 / mcp)) * (POST["T_B"] - T_IN)


if __name__ == "__main__":
    print(json.dumps(dict(water=WATER, geometry=geometry(), correlations=correlations()), indent=1))
