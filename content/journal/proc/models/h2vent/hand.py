"""Two-vent natural ventilation of a light-gas leak (Linden, Lane-Serff & Smeed 1990; Linden 1999), as published (source at the
floor) and with the plume rise measured from the leak's own height. Measured data digitized from Houssin-Agbomson et al. (2013)."""
import math
from scipy.optimize import brentq
RA, G = 28.96, 9.81; M = {"He": 4.0026, "H2": 2.01588}; H, W, DS = 2.10, 0.90, 0.0272
def plumeC(alpha=.1): return 6 * alpha / 5 * (9 * alpha / 10) ** (1 / 3) * math.pi ** (2 / 3)
def layer(Q, gas="He", h=0.0, ht=.19, hb=.19, cd=.5, alpha=.1, virtual=False):
    """Q in NL/min. Returns upper-layer volume fraction (%), interface height (m), vent flow (m3/s). The paper's Eq. (4) uses sqrt(C) with C=0.5."""
    q = Q / 60000 * 293.15 / 273.15; g0 = G * (1 - M[gas] / RA); St, Sb = W * ht, W * hb; C = plumeC(alpha)
    A = math.sqrt(cd) * St * Sb / math.sqrt(.5 * (St ** 2 + Sb ** 2)); zv = 5 * (DS / 2) / (6 * alpha) if virtual else 0.0
    f = lambda z: C ** 3 * (z - h + zv) ** 5 / (H - z) - A ** 2
    if f(H - 1e-6) < 0 or f(h + 1e-9) > 0: zi = h if f(h + 1e-9) > 0 else H
    else: zi = brentq(f, h + 1e-9, H - 1e-6)
    r = zi - h + zv; X = (q * q / g0) ** (1 / 3) / C * r ** (-5 / 3); return min(100 * X, 100.), zi, q / X
# measured peak concentration, % (pole 1, pole 2), digitized from the figures; reading error about 0.1 (Fig. 6) and 0.5 (Figs 8, 11, 12)
EXP = {(.27, .19): {1: (.17, .14), 5: (.56, .55), 10: (.82, .78), 15: (1.12, 1.10), 20: (1.28, 1.24), 35: (2.18, 2.12), 70: (3.45, 3.30), 105: (4.70, 4.50), 140: (5.57, 5.35), 210: (7.40, 7.00)},
       (1.07, .19): {5: (.98, .98), 10: (1.7, 1.66), 20: (2.6, 2.55), 35: (4.5, 4.4), 70: (6.3, 6.1), 105: (9.2, 8.8), 140: (11.0, 10.5), 210: (13.8, 12.7)},
       (1.38, .19): {5: (1.55, 1.53), 10: (2.45, 2.43), 20: (4.6, 4.55), 35: (7.4, 7.4), 70: (10.9, 10.8), 140: (16.2, 15.9), 210: (19.7, 19.4)},
       (1.58, .19): {210: (27.5, 26.8)}, (1.68, .19): {210: (32.0, 31.0)}, (1.88, .19): {210: (47., 47.)}, (1.97, .19): {210: (55.5, 57.0)},
       (1.58, .045): {5: (3.1, 3.1), 10: (4.7, 4.6), 20: (7.0, 7.0), 35: (12.8, 12.6), 70: (18.0, 17.5), 140: (25.3, 25.3), 210: (30.3, 30.3)},
       (1.68, .045): {5: (3.0, 2.9), 10: (4.6, 4.4), 20: (9.3, 8.7), 35: (16.6, 16.8), 70: (23.4, 23.6), 210: (34.6, 33.5)}}
# measured profile at 210 NL/min, release at 0.27 m (Fig. 5B): altitude (m), %
PROF = {"pole1": [(.28, .02), (.50, .04), (.73, .08), (.95, .08), (1.17, .10), (1.39, 1.18), (1.61, 7.2), (1.83, 7.33), (2.05, 7.40)],
        "pole2": [(.18, .10), (.40, .30), (.62, .27), (.84, .21), (1.06, .27), (1.28, 1.10), (1.50, 5.3), (1.72, 6.95), (1.94, 7.0)]}
if __name__ == "__main__":
    for (h, ht), d in EXP.items():
        for Q, e in d.items():
            a = layer(Q, ht=ht); b = layer(Q, h=h, ht=ht); c = layer(Q, h=h, ht=ht, virtual=True); print(h, ht, Q, "exp %.2f" % (sum(e) / 2), "floor %.2f z%.2f" % a[:2], "height %.2f z%.2f" % b[:2], "+virtual %.2f z%.2f" % c[:2])
