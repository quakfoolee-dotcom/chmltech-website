from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.18  # Direction (min)
B2 = 0.6  # Curvature (min²)
B3 = 0.3  # Damping (min²)
B4 = 0.2  # Initial rate (min⁻¹)
B5 = 0.45  # Rate limit (min⁻¹)
B6 = B1 / B2  # Undamped change (min⁻¹)
B7 = B4 + B6  # Undamped rate (min⁻¹)
B8 = B1 / (B2 + B3)  # Damped change (min⁻¹)
B9 = B4 + B8  # Damped rate (min⁻¹)
B10 = B5 - B9  # Rate margin (min⁻¹)
B11 = max(0, B1 / (B5 - B4) - B2)  # Minimum damping (min²)

print('Undamped change (min⁻¹) = ', format(B6, ".8g"), sep="")
print('Undamped rate (min⁻¹) = ', format(B7, ".8g"), sep="")
print('Damped change (min⁻¹) = ', format(B8, ".8g"), sep="")
print('Damped rate (min⁻¹) = ', format(B9, ".8g"), sep="")
print('Rate margin (min⁻¹) = ', format(B10, ".8g"), sep="")
print('Minimum damping (min²) = ', format(B11, ".8g"), sep="")
