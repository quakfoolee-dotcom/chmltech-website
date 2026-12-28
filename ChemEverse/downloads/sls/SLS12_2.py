from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 70.0  # First limit (L/(m² h))
B2 = 42.0  # Second limit (L/(m² h))
B3 = 4.0  # First bulk (g/L)
B4 = 8.0  # Second bulk (g/L)
B5 = 10.0  # Third bulk (g/L)
B6 = B1 - B2  # Flux difference (L/(m² h))
B7 = log(B4 / B3)  # Log ratio
B8 = B6 / B7  # Transfer (L/(m² h))
B9 = exp(B1 / B8)  # First enrichment
B10 = B3 * B9  # Threshold (g/L)
B11 = B8 * log(B10 / B5)  # Third limit (L/(m² h))

print('Flux difference (L/(m² h)) = ', format(B6, ".8g"), sep="")
print('Log ratio = ', format(B7, ".8g"), sep="")
print('Transfer (L/(m² h)) = ', format(B8, ".8g"), sep="")
print('First enrichment = ', format(B9, ".8g"), sep="")
print('Threshold (g/L) = ', format(B10, ".8g"), sep="")
print('Third limit (L/(m² h)) = ', format(B11, ".8g"), sep="")
