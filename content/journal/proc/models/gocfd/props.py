"""Property data for the graphene oxide oxidation CFD study (Chmltech Online Journal).
Every value is tied to a source in SOURCES; values marked 'assumed' are stated as assumptions in the paper and varied.
Units SI unless stated."""
import numpy as np

KCAL = 4184.0
M_H2SO4, M_H2O, M_KMNO4 = 98.08e-3, 18.015e-3, 158.03e-3   # kg/mol

SOURCES = {
 "craig1940": "Craig DN, Vinal GW. Thermodynamic properties of sulfuric-acid solutions and their relation to the "
              "electromotive force and heat of reaction of the lead storage battery. J Res Natl Bur Stand 1940;24:475-90.",
 "vinal1933": "Vinal GW, Craig DN. The viscosity of sulphuric-acid solutions used for battery electrolytes. "
              "Bur Stand J Res 1933;10:781-93.",
 "ocana2018": "Ocana L, Campillo-Robles JM, Bou-Ali MM. Review and analysis of thermophysical properties of a sulfuric "
              "acid-water electrolyte. J Chem Eng Data 2018;63:3572-83. doi:10.1021/acs.jced.8b00466",
 "lakhe2020": "Lakhe P et al. Graphene oxide synthesis: reaction calorimetry and safety. Ind Eng Chem Res 2020;59:9004-14. "
              "doi:10.1021/acs.iecr.0c00644",
 "park2017":  "Park WK et al. Toward green synthesis of graphene oxide using recycled sulfuric acid via Couette-Taylor "
              "flow. ACS Omega 2017;2:186-92. doi:10.1021/acsomega.6b00352",
 "le2023":    "Le HN et al. Improving safety and efficiency in graphene oxide production technology. J Mater Res "
              "Technol 2023;24:4440-53. doi:10.1016/j.jmrt.2023.04.050",
}

# --- Relative apparent molal heat content Phi_L - Phi_L0 (kcal per mol H2SO4) vs n = mol H2O / mol H2SO4, 25 C
#     Craig & Vinal 1940, Table 1 (heat released on dilution to infinite dilution).
PHI_N = np.array([0.0, 0.5, 1.0, 2.0, 3.0, 4.0, 6.0, 8.0, 10.0, 15.0, 20.0, 25.0, 50.0, 100.0])
PHI_KCAL = np.array([23.54, 19.73, 16.72, 13.58, 11.66, 10.41, 8.80, 7.88, 7.30, 6.55, 6.23, 6.07, 5.78, 5.62])
# n = 1.0: 16.72 kcal/mol as printed in Craig and Vinal (1940) Table 1 (column 4 + 5.02); an earlier OCR reading gave 18.72 (red team M1)

# --- Specific heat (cal/g/K) vs wt% H2SO4 at 20 C, Craig & Vinal 1940 Table 2 (smoothed, Biron's data); 0 = water.
CP_W = np.array([0.0, 0.68, 1.34, 2.65, 3.50, 5.16, 9.82, 15.36, 21.40, 25.39, 30.34, 35.25, 37.69, 40.49, 43.75,
                 47.57, 52.13, 57.65, 64.47, 73.13, 77.91, 81.33, 84.48, 85.48, 89.36, 91.81, 94.82, 97.44, 100.0]) / 100
CP_CAL = np.array([0.9988, 0.9937, 0.9877, 0.9762, 0.9688, 0.9549, 0.9177, 0.8767, 0.8339, 0.8041, 0.7647, 0.7238,
                   0.7023, 0.6770, 0.6476, 0.6153, 0.5801, 0.5420, 0.5012, 0.4628, 0.4518, 0.4481, 0.4408, 0.4346,
                   0.4016, 0.3787, 0.3554, 0.3404, 0.3352])
# water at 20 C: 0.9988 cal/g/K (4.179 J/g/K)


def n_of_w(w):
    """mol water per mol H2SO4 for mass fraction w of H2SO4."""
    w = np.asarray(w, float)
    return (1 - w) / M_H2O / (w / M_H2SO4)


def phiL(n):
    """kJ/mol H2SO4 released on diluting a solution of n (mol H2O/mol acid) to infinite dilution (Craig & Vinal 1940),
    piecewise-linear in n between the tabulated points."""
    n = np.asarray(n, float)
    return np.interp(n, PHI_N, PHI_KCAL) * KCAL / 1000.0   # beyond n=100 held at the n=100 value (w < 5 %)


def cp(w):
    """J/kg/K of aqueous H2SO4 at mass fraction w (20 C data, temperature dependence neglected)."""
    return np.interp(np.asarray(w, float), CP_W, CP_CAL) * KCAL


def q_mix(y, w_acid=0.96):
    """Heat released (J per kg of final mixture) when a mass fraction y of acid of strength w_acid is mixed with
    (1-y) of water at the same temperature."""
    y = np.asarray(y, float)
    wa = y * w_acid
    nacid = wa / M_H2SO4                                   # mol H2SO4 per kg mixture
    with np.errstate(divide="ignore", invalid="ignore"):
        nmix = np.where(wa > 0, n_of_w(np.where(wa > 0, wa, 0.5)), 1e9)
    return nacid * (phiL(n_of_w(w_acid)) - phiL(nmix)) * 1000.0


def t_adiabatic_mix(y, T_acid, T_water, w_acid=0.96):
    """Temperature after adiabatic mixing of mass fraction y of acid (at T_acid) with water (at T_water)."""
    y = np.asarray(y, float)
    H_in = y * cp(w_acid) * T_acid + (1 - y) * cp(0.0) * T_water   # sensible heat relative to 0 C
    return (H_in + q_mix(y, w_acid)) / cp(y * w_acid)


# --- Densities (kg/m3). 96 wt% acid: handbook value 1835 at 20 C (assumed, +/-1%); dilute side from Ocana 2018 fit.
RHO_ACID96 = 1835.0
def rho_dilute(w, T):
    """Ocana et al. 2018 fit, valid w 0-0.5, 273-373 K (their stated extrapolation range)."""
    T = np.asarray(T, float)
    return 1122 - 0.5076 * T + 2.484e-4 * T**2 + 976.4 * w - 1.015 * w * T + 237.8 * w**2

# --- Heats for the oxidation chemistry (Lakhe 2020, per mol KMnO4)
DH_SOL_ACID_ONLY = 79.1e3      # J/mol, KMnO4 into H2SO4 alone, 10 C
DH_SOL_WITH_GRAPHITE = 116.3e3 # J/mol, with graphite present (average)
DH_SOL_LEE = 49.1e3            # J/mol, Lee et al. 2013 as quoted by Lakhe 2020
DH_RXN = 133e3                 # J/mol, oxidation, non-acid-soaked, ~constant with rpm
DT_AD_LAKHE = 16.0             # K, Lakhe Table 5, at 33 C, ~500 g reaction mass

# --- Viscosity of the graphite/oxidant slurry (Park 2017, 25 C): ~50 cP before oxidation, 85-200 cP after 60 min,
#     ~10,000 cP after 24 h (Hummers).  Dilute acid after quench ~ 2-3 cP (Vinal & Craig 1933, 40-50 wt%, 25-30 C).
MU_SLURRY = (0.05, 0.2)
MU_SLURRY_LATE = 10.0
MU_QUENCHED = 2.5e-3

# --- Thermal conductivity (assumed; varied +/-30%): concentrated acid ~0.35, dilute ~0.5 W/m/K
K_ACID, K_DILUTE = 0.35, 0.50

T_SAFE = 55.0   # C, Mn2O7 line used as the safety criterion (Lakhe 2020 and literature it cites)

if __name__ == "__main__":
    print("n(96%) =", float(n_of_w(0.96)), " PhiL(96%) kJ/mol =", float(phiL(n_of_w(0.96))))
    for y in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8):
        print(f"y={y:.1f} w={0.96*y:.3f} q={q_mix(y)/1e3:7.1f} kJ/kg  T_ad(31/29C)={t_adiabatic_mix(y,31,29):6.1f} C")
    yy = np.linspace(0.01, 0.99, 981); TT = t_adiabatic_mix(yy, 31, 29)
    i = int(np.argmax(TT)); print("max T_ad", TT[i], "at y", yy[i], "w", 0.96*yy[i])
