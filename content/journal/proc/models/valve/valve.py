"""Geometry, water properties and hand methods for the valve cavitation study (Chmltech Online Journal, Vol. 106, Issue 34).

Two axisymmetric restrictions in a 2 in. Schedule 40 line (inside diameter 52.5 mm), water at 20 °C:
  orifice : a square-edged orifice plate, beta = 0.5, 1 mm thick (ISO 5167-2 geometry), used to check the method;
  trim    : the trim of a single-seated globe valve with a flat-faced disc plug, flow under the plug (flow to open):
            a 38 mm square-edged seat bore in a 6 mm seat ring, a 46 mm disc plug 10 mm thick on a 12 mm stem, an 84 mm body
            chamber 40 mm long behind the plug, and a body outlet that steps back to the pipe in three 10 mm steps
            (diameters 74, 64 and 52.5 mm). Every wall is parallel or normal to the axis: the cavitating solver of this
            OpenFOAM build (and interFoam) failed at the first time step on meshes with sloping cells (a chamfered seat or a
            conical outlet), while the single-phase solvers ran on them.
            The S-shaped body passages of a real globe valve are not axisymmetric and are left out: the inlet pipe leads
            straight to the seat ring and the chamber behind the plug leads straight to the outlet pipe.
Hand methods: ISO 5167-2 (Reader-Harris/Gallagher discharge coefficient, pressure loss) and IEC 60534-2-1 (liquid sizing,
liquid pressure recovery factor F_L, liquid critical pressure ratio factor F_F, choked pressure drop).
"""
import math

# ---- line and water ------------------------------------------------------------------------------------------------
D = 0.0525                     # 2 in. Sch 40 inside diameter, m
R = D / 2
T_C = 20.0
RHO = 998.21                   # kg/m3, IAPWS-95 at 20 degC, 0.1 MPa
MU = 1.0016e-3                 # Pa s, IAPWS 2008 at 20 degC
NU = MU / RHO
PV = 2339.2                    # Pa, saturation pressure at 20 degC (IAPWS-95)
PC = 22.064e6                  # Pa, critical pressure of water
RE_D = 1.0e5                   # pipe Reynolds number of the single-phase runs
U_PIPE = RE_D * NU / D         # m/s
Q = U_PIPE * math.pi * R ** 2  # m3/s

# ---- orifice plate (validation) -------------------------------------------------------------------------------------
BETA = 0.5
D_O = BETA * D
E_PLATE = 1.0e-3               # plate thickness, m (e/D = 0.019 <= 0.02, square edge, no bevel)

# ---- globe valve trim -----------------------------------------------------------------------------------------------
TRIM = dict(Ds=0.038, Dp=0.046, Dstem=0.012, Db=0.084, ts=0.006, tp=0.010, Lc=0.040, Lt=0.030, Rstep=(0.037, 0.032))
LIFTS = {"full": 0.25, "half": 0.125, "quarter": 0.0625}     # lift as a fraction of the seat bore diameter


def trim(lift="full"):
    g = dict(TRIM); g["h"] = LIFTS[lift] * g["Ds"]; g["lift"] = lift
    g["A_seat"] = math.pi * g["Ds"] ** 2 / 4
    g["A_curtain"] = math.pi * g["Ds"] * g["h"]
    return g


# ---- ISO 5167-2 ----------------------------------------------------------------------------------------------------
def rhg_C(beta, re_d, taps="corner", D=D):
    """Reader-Harris/Gallagher (1998) discharge coefficient, ISO 5167-2:2003 Eq. (4)."""
    if taps == "corner": L1 = L2 = 0.0
    elif taps == "D-D/2": L1, L2 = 1.0, 0.47
    else: L1 = L2 = 0.0254 / D                          # flange taps
    M2 = 2 * L2 / (1 - beta)
    A = (19000 * beta / re_d) ** 0.8
    C = (0.5961 + 0.0261 * beta ** 2 - 0.216 * beta ** 8 + 0.000521 * (1e6 * beta / re_d) ** 0.7
         + (0.0188 + 0.0063 * A) * beta ** 3.5 * (1e6 / re_d) ** 0.3
         + (0.043 + 0.080 * math.exp(-10 * L1) - 0.123 * math.exp(-7 * L1)) * (1 - 0.11 * A) * beta ** 4 / (1 - beta ** 4)
         - 0.031 * (M2 - 0.8 * M2 ** 1.1) * beta ** 1.3)
    if D < 0.07112: C += 0.011 * (0.75 - beta) * (2.8 - D / 0.0254)
    return C


def iso_loss_ratio(beta, C):
    """Pressure loss over differential pressure, ISO 5167-2:2003 Eq. (7)."""
    a = math.sqrt(1 - beta ** 4 * (1 - C ** 2)); b = C * beta ** 2
    return (a - b) / (a + b)


# ---- IEC 60534-2-1 -------------------------------------------------------------------------------------------------
def FF(pv=PV, pc=PC):
    return 0.96 - 0.28 * math.sqrt(pv / pc)


def kv(q_m3s, dp_pa, rho=RHO):
    """Flow coefficient Kv (m3/h of water at 1 bar pressure drop) from flow and pressure drop."""
    return q_m3s * 3600 / math.sqrt(dp_pa / 1e5 / (rho / 999.1))


def dp_choked(FL, p1, pv=PV):
    return FL ** 2 * (p1 - FF(pv) * pv)


def q_iec(Kv, FL, p1, p2, rho=RHO, pv=PV):
    """IEC flow (m3/s) for a valve without fittings: the lesser of the non-choked flow and the choked flow."""
    dp = min(p1 - p2, dp_choked(FL, p1, pv))
    return Kv / 3600 * math.sqrt(dp / 1e5 / (rho / 999.1))


if __name__ == "__main__":
    print(f"U_pipe {U_PIPE:.4f} m/s, Q {Q * 3600:.3f} m3/h, FF {FF():.4f}")
    for t in ("corner", "D-D/2"): print(t, f"C {rhg_C(BETA, RE_D, t):.5f}")
    C = rhg_C(BETA, RE_D, "corner"); print("loss ratio", f"{iso_loss_ratio(BETA, C):.4f}")
    for l in LIFTS: g = trim(l); print(l, f"h {g['h'] * 1000:.2f} mm, curtain/seat {g['A_curtain'] / g['A_seat']:.3f}")
