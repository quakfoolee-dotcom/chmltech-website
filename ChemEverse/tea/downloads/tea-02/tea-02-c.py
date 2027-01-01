from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 12  # Mean conductivity (S/m)
B6 = 1  # Process SD (S/m)
B7 = 0.1  # Gauge SD (S/m)
B8 = 11.5  # Lower limit (S/m)
B9 = 0.98  # Purity pass (fraction)
B10 = 100  # Annual lot rate (lots/y)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 8 <= B5 <= 16:
    raise ValueError("B5 must be between 8 and 16.")
if type(B6) not in (int, float) or not 0.3 <= B6 <= 3:
    raise ValueError("B6 must be between 0.3 and 3.")
if type(B7) not in (int, float) or not 0.05 <= B7 <= 1.5:
    raise ValueError("B7 must be between 0.05 and 1.5.")
if type(B8) not in (int, float) or not 8 <= B8 <= 14:
    raise ValueError("B8 must be between 8 and 14.")
if type(B9) not in (int, float) or not 0.5 <= B9 <= 1:
    raise ValueError("B9 must be between 0.5 and 1.")
if type(B10) not in (int, float) or not 10 <= B10 <= 200:
    raise ValueError("B10 must be between 10 and 200.")

B13 = sqrt(B6 ** 2 + B7 ** 2)  # Measured SD (S/m)
B14 = (B5 - B8) / B13  # Standard margin (1)
B15 = 1 / (1 + exp(-1.702 * B14))  # Conductivity pass estimate (fraction)
B16 = B15 * B9  # Joint release estimate (fraction)
B17 = B16 * B10  # Expected releases (lots/y)

print('Measured SD (S/m) = ', format(B13, '.8g'), sep='')
print('Standard margin (1) = ', format(B14, '.8g'), sep='')
print('Conductivity pass estimate (fraction) = ', format(B15, '.8g'), sep='')
print('Joint release estimate (fraction) = ', format(B16, '.8g'), sep='')
print('Expected releases (lots/y) = ', format(B17, '.8g'), sep='')
