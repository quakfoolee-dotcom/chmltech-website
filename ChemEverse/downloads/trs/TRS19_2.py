from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1  # Common outage (%)
B2 = 0.05  # A conditional
B3 = 0.04  # B conditional
B4 = B1 / 100  # Shared fraction
B5 = max(0, B2 + B3 - 1)  # Lower residual
B6 = min(B2, B3)  # Upper residual
B7 = 100 * (B4 + (1 - B4) * B5)  # Lower joint (%)
B8 = 100 * (B4 + (1 - B4) * B6)  # Upper joint (%)
B9 = B8 - B7  # Width (percentage points)

print('Shared fraction = ', format(B4, ".8g"), sep="")
print('Lower residual = ', format(B5, ".8g"), sep="")
print('Upper residual = ', format(B6, ".8g"), sep="")
print('Lower joint (%) = ', format(B7, ".8g"), sep="")
print('Upper joint (%) = ', format(B8, ".8g"), sep="")
print('Width (percentage points) = ', format(B9, ".8g"), sep="")
