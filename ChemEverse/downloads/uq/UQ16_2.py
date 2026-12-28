from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 100  # Feed (mg/L)
B2 = 0.5  # Rate (min⁻¹)
B3 = 20  # Limit (mg/L)
B4 = 4  # Run count
B5 = 50  # Campaign cap (%)
B6 = log(B1 / B3) / B2  # Crossing (min)
B7 = max(0, min(4, B6 - 2))  # Early window (min)
B8 = 100 * B7 / 4  # Exceedance (%)
B9 = (1 - B8 / 100) ** B4  # No excursion probability
B10 = 100 * (1 - B9)  # Any excursion (%)
B11 = B10 - B5  # Excess (percentage points)

print('Crossing (min) = ', format(B6, ".8g"), sep="")
print('Early window (min) = ', format(B7, ".8g"), sep="")
print('Exceedance (%) = ', format(B8, ".8g"), sep="")
print('No excursion probability = ', format(B9, ".8g"), sep="")
print('Any excursion (%) = ', format(B10, ".8g"), sep="")
print('Excess (percentage points) = ', format(B11, ".8g"), sep="")
