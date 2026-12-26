"""What can be said about a mixing tee without CFD: mixed temperature, jet pattern, and how much of a temperature swing in the water reaches the metal."""
import math
QC, QH, DM, DB, NU = 9.0, 6.0, .14, .10, 9.0e-7
UC, UH = QC * 1e-3 / (math.pi * DM ** 2 / 4), QH * 1e-3 / (math.pi * DB ** 2 / 4); UM = (QC + QH) * 1e-3 / (math.pi * DM ** 2 / 4)
def mixed(qc=QC, qh=QH): return qh / (qc + qh)
def momentum_ratio(uc=UC, uh=UH, dm=DM, db=DB):
    """Main momentum through the projected jet width / branch momentum (Kamide et al. 2009). Above 1.35 wall jet, 0.35 to 1.35 deflecting jet, below 0.35 impinging jet."""
    return uc ** 2 * dm * db / (math.pi / 4 * db ** 2 * uh ** 2)
STEELS = {"stainless": dict(k=15., a=3.9e-6, E=193e9, al=16.5e-6, nu=.3), "carbon": dict(k=50., a=1.35e-5, E=203e9, al=12e-6, nu=.3)}
def film(U=UM, D=DM, k=.61, Pr=6.0, nu=NU): Re = U * D / nu; return .023 * Re ** .8 * Pr ** .4 * k / D          # Dittus-Boelter
def pass_ratio(f, h, s="stainless"):
    """Amplitude of the metal surface temperature / amplitude in the water, thick wall, sine wave of frequency f."""
    q = STEELS[s]; b = h / (q["k"] * math.sqrt(math.pi * f / q["a"])); return 1 / math.sqrt(1 + 2 / b + 2 / b ** 2)
def stress(dT, s="stainless"): q = STEELS[s]; return q["E"] * q["al"] * dT / (1 - q["nu"])                                  # fully restrained skin, Pa
if __name__ == "__main__":
    h = film(); print("mixed", mixed(), "M", momentum_ratio(), "Um", UM, "h", h, "Ri", 9.81 * 2.83e-4 * 17 * DM / UM ** 2)
    for s in STEELS: print(s, "MPa/K", stress(1, s) / 1e6, {f: round(pass_ratio(f, h, s), 3) for f in (.1, .3, 1, 3.5, 10)}, {f: round(pass_ratio(f, film(U=5 * UM), s), 3) for f in (.1, .3, 1, 3.5, 10)})
