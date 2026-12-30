# ADS06 · Packed-bed conservation equations and axial dispersion
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

length = 1.5  # Bed length (m)
velocity = 0.03  # Interstitial velocity (m/s)
distcoef = 0.006  # Linear distribution coefficient (m³/kg)
dispersion = 6e-05  # Axial dispersion (m²/s)
concentration = 4  # Feed concentration (mol/m³)

superficial = 0.4*velocity  # Superficial velocity (m/s)
retard = 1+400*distcoef/0.4  # Retardation (1)
drift = velocity/retard  # Effective drift velocity (m/s)
peclet = velocity*length/dispersion  # Axial Péclet number (1)
voidtime = length/velocity/60  # Void travel time (min)
meantime = retard*voidtime  # Mean arrival time (min)
sigma = sqrt(2*dispersion*length*retard**2/velocity**3)/60  # Arrival standard deviation (min)
relativewidth = sigma/meantime  # Relative temporal spread (1)
inventory = 0.4*retard*concentration*length  # Saturated inventory per area (mol/m²)
feedcheck = superficial*concentration*meantime*60  # Feed inventory equivalent (mol/m²)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Superficial velocity (m/s) = ' + display(superficial))
print('Retardation (dimensionless) = ' + display(retard))
print('Effective drift velocity (m/s) = ' + display(drift))
print('Axial Péclet number (dimensionless) = ' + display(peclet))
print('Void travel time (min) = ' + display(voidtime))
print('Mean arrival time (min) = ' + display(meantime))
print('Arrival standard deviation (min) = ' + display(sigma))
print('Relative temporal spread (dimensionless) = ' + display(relativewidth))
print('Saturated inventory per area (mol/m²) = ' + display(inventory))
print('Feed inventory equivalent (mol/m²) = ' + display(feedcheck))
