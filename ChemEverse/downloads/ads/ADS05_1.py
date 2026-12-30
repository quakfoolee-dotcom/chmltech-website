# ADS05 · Adsorption kinetics, film resistance and intraparticle diffusion
# Synthetic example 1
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

radius = 1.5  # Pellet radius (mm)
diff = 3  # Diffusivity multiplier for 10⁻¹⁰ m²/s (1)
film = 10  # Film coefficient (mm/s)
time = 5  # Step contact time (min)
conc = 2  # External concentration (mol/m³)
k_eq = 0.35  # Equilibrium coefficient (m³/kg)

r = radius/1000  # Pellet radius in SI (m)
de = diff*1e-10  # Effective diffusivity in SI (m²/s)
tf = 700*k_eq*r/(3*film/1000)  # Film characteristic time (s)
td = r*r/(15*de)  # Internal diffusion characteristic time (s)
kl = 1/(tf+td)  # LDF rate coefficient (s⁻¹)
bi = film/1000*r/(700*k_eq*de)  # Mass transfer Biot number (1)
pct = 100*td/(tf+td)  # Internal resistance fraction (%)
qstar = k_eq*conc  # Equilibrium loading (mol/kg)
f = 1-exp(-kl*time*60)  # Finite-time uptake fraction (1)
qbar = qstar*f  # Finite-time loading (mol/kg)
t90 = log(10)/kl/60  # Time to 90% equilibrium (min)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Pellet radius in SI (m) = ' + display(r))
print('Effective diffusivity in SI (m²/s) = ' + display(de))
print('Film characteristic time (s) = ' + display(tf))
print('Internal diffusion characteristic time (s) = ' + display(td))
print('LDF rate coefficient (s⁻¹) = ' + display(kl))
print('Mass transfer Biot number (dimensionless) = ' + display(bi))
print('Internal resistance fraction (%) = ' + display(pct))
print('Equilibrium loading (mol/kg) = ' + display(qstar))
print('Finite-time uptake fraction (dimensionless) = ' + display(f))
print('Finite-time loading (mol/kg) = ' + display(qbar))
print('Time to 90% equilibrium (min) = ' + display(t90))
