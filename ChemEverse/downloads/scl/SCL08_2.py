from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.132  # Bypass fraction (–)
B2 = 32.0  # Total flow (L/min)
B3 = 230.0  # Installed volume (L)
B4 = 0.7875  # Active volume fraction (–)
B5 = B1 * B2  # Bypass flow (L/min)
B6 = B2 - B5  # Mixed path flow (L/min)
B7 = B3 * B4  # Active volume (L)
B8 = B7 / B6  # Mixed path mean (min)
B9 = exp(-5 / B8)  # Unreleased main fraction (–)
B10 = 100 * (1 - (1 - B1) * B9)  # Early recovery (%)

print('Bypass flow (L/min) = ', format(B5, ".8g"), sep="")
print('Mixed path flow (L/min) = ', format(B6, ".8g"), sep="")
print('Active volume (L) = ', format(B7, ".8g"), sep="")
print('Mixed path mean (min) = ', format(B8, ".8g"), sep="")
print('Unreleased main fraction (–) = ', format(B9, ".8g"), sep="")
print('Early recovery (%) = ', format(B10, ".8g"), sep="")
