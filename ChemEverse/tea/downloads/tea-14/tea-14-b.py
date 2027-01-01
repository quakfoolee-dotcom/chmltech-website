from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = -0.75  # Shock correlation (1)
B6 = 6  # Price SD ($/kg sold)
B7 = 5  # Cost SD ($/kg sold)
B8 = 1500  # Mean NPV ($k)
B9 = 90  # Annual sales (t/y)
B10 = 0.1  # Discount rate (fraction)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not -0.95 <= B5 <= 0.95:
    raise ValueError("B5 must be between -0.95 and 0.95.")
if type(B6) not in (int, float) or not 1 <= B6 <= 15:
    raise ValueError("B6 must be between 1 and 15.")
if type(B7) not in (int, float) or not 1 <= B7 <= 15:
    raise ValueError("B7 must be between 1 and 15.")
if type(B8) not in (int, float) or not -6000 <= B8 <= 6000:
    raise ValueError("B8 must be between -6000 and 6000.")
if type(B9) not in (int, float) or not 30 <= B9 <= 120:
    raise ValueError("B9 must be between 30 and 120.")
if type(B10) not in (int, float) or not 0.02 <= B10 <= 0.2:
    raise ValueError("B10 must be between 0.02 and 0.2.")

B13 = B5 * B6 * B7  # Covariance ($²/kg²)
B14 = sqrt(B6 ** 2 + B7 ** 2 - 2 * B13)  # Margin SD ($/kg)
B15 = (1 - (1 + B10) ** (-10)) / B10  # Present worth factor (y)
B16 = B14 * B9 * B15  # NPV SD ($k)
B17 = B8 / B16  # Distance above zero (1)
B18 = 1 / (1 + exp(1.702 * B17))  # Approximate loss probability (fraction)

print('Covariance ($²/kg²) = ', format(B13, '.8g'), sep='')
print('Margin SD ($/kg) = ', format(B14, '.8g'), sep='')
print('Present worth factor (y) = ', format(B15, '.8g'), sep='')
print('NPV SD ($k) = ', format(B16, '.8g'), sep='')
print('Distance above zero (1) = ', format(B17, '.8g'), sep='')
print('Approximate loss probability (fraction) = ', format(B18, '.8g'), sep='')
