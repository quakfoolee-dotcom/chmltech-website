from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 50  # Initial excess (K)
B2 = 25  # Final excess (K)
B3 = 10  # Duration (min)
B4 = 100  # Capacitance (kJ/K)
B5 = 20  # Forecast time (min)
B6 = 14  # Upper threshold (K)
B7 = B2 / B1  # Remaining fraction
B8 = log(1 / B7) / B3  # Rate (min⁻¹)
B9 = B4 * B8  # Conductance (kJ/(min K))
B10 = log(2) / B8  # Half-time (min)
B11 = B1 * exp(-B8 * B5)  # Forecast excess (K)
B12 = B6 - B11  # Clearance (K)

print('Remaining fraction = ', format(B7, ".8g"), sep="")
print('Rate (min⁻¹) = ', format(B8, ".8g"), sep="")
print('Conductance (kJ/(min K)) = ', format(B9, ".8g"), sep="")
print('Half-time (min) = ', format(B10, ".8g"), sep="")
print('Forecast excess (K) = ', format(B11, ".8g"), sep="")
print('Clearance (K) = ', format(B12, ".8g"), sep="")
