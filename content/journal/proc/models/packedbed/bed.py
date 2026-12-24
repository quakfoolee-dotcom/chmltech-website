"""Packed bed: Ergun equation, the linear decay theory and the worked vessel (Chmltech Online Journal, packed bed paper)."""
import math
from scipy.special import jn_zeros
J11 = float(jn_zeros(1, 1)[0])              # 3.8317, first zero of J1: slowest axisymmetric mode in a round vessel
RHO, MU = 11.5, 1.82e-5                     # nitrogen at 20 degC and 10 bar(a): ideal gas density, dynamic viscosity (Pa s)
R = 0.5; D = 2 * R                          # vessel
U0 = 0.30                                   # superficial velocity (m/s)
EPS, DP, L = 0.38, 3e-3, 2.0                # base bed
HS = 0.30                                   # head space above the bed (m)

def ergun(U, dp=DP, eps=EPS, rho=RHO, mu=MU):
    a = 150 * mu * (1 - eps) ** 2 / (eps ** 3 * dp ** 2); b = 1.75 * rho * (1 - eps) / (eps ** 3 * dp)
    return a, b, a * U + b * U * U          # Pa s/m2, Pa s2/m3, Pa/m
def DF(dp=DP, eps=EPS):                     # OpenFOAM DarcyForchheimer coefficients: S = -(mu D + rho|U| F/2) U
    return 150 * (1 - eps) ** 2 / (eps ** 3 * dp ** 2), 2 * 1.75 * (1 - eps) / (eps ** 3 * dp)
def decay(U=U0, dp=DP, eps=EPS):
    """Decay rate (1/m) of the slowest radial velocity unevenness, linearised about uniform flow."""
    a, b, _ = ergun(U, dp, eps); return J11 / R * math.sqrt((a + 2 * b * U) / (a + b * U))
