from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 3.8  # Shaft frequency (1/s)
B2 = 28.0  # Yield stress (Pa)
B3 = 1.8  # Consistency (Pa s⁰·⁵)
B4 = 0.675  # Impeller diameter (m)
B5 = 11 * B1  # Representative shear rate (1/s)
B6 = B3 * sqrt(B5)  # Viscous stress (Pa)
B7 = B2 + B6  # Total shear stress (Pa)
B8 = B7 / B5  # Apparent viscosity (Pa s)
B9 = 100 * B2 / B7  # Yield contribution (%)
B10 = 1100 * B1 * B4 ** 2 / B8  # Effective Reynolds number (–)

print('Representative shear rate (1/s) = ', format(B5, ".8g"), sep="")
print('Viscous stress (Pa) = ', format(B6, ".8g"), sep="")
print('Total shear stress (Pa) = ', format(B7, ".8g"), sep="")
print('Apparent viscosity (Pa s) = ', format(B8, ".8g"), sep="")
print('Yield contribution (%) = ', format(B9, ".8g"), sep="")
print('Effective Reynolds number (–) = ', format(B10, ".8g"), sep="")
