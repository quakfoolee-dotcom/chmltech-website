from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 4  # Approval delay (months)
B6 = 85  # Annual minimum (t/y)
B7 = 60  # Annual call-off rate (t/y)
B8 = 108  # Supply rate (t/y)
B9 = 52  # Net price ($/kg)
B10 = 0.5  # Shortfall payment (fraction)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 0 <= B5 <= 12:
    raise ValueError("B5 must be between 0 and 12.")
if type(B6) not in (int, float) or not 10 <= B6 <= 120:
    raise ValueError("B6 must be between 10 and 120.")
if type(B7) not in (int, float) or not 0 <= B7 <= 130:
    raise ValueError("B7 must be between 0 and 130.")
if type(B8) not in (int, float) or not 10 <= B8 <= 130:
    raise ValueError("B8 must be between 10 and 130.")
if type(B9) not in (int, float) or not 25 <= B9 <= 90:
    raise ValueError("B9 must be between 25 and 90.")
if type(B10) not in (int, float) or not 0 <= B10 <= 1:
    raise ValueError("B10 must be between 0 and 1.")

B13 = (12 - B5) / 12  # Contract share (fraction)
B14 = min(B7, B8) * B13  # Delivered mass (t)
B15 = min(B6, B8) * B13  # Eligible floor (t)
B16 = max(0, B15 - B14)  # Covered shortfall (t)
B17 = B16 * B10 * B9  # Shortfall proceeds ($k)
B18 = B14 * B9 + B17  # Year-one receipts ($k)

print('Contract share (fraction) = ', format(B13, '.8g'), sep='')
print('Delivered mass (t) = ', format(B14, '.8g'), sep='')
print('Eligible floor (t) = ', format(B15, '.8g'), sep='')
print('Covered shortfall (t) = ', format(B16, '.8g'), sep='')
print('Shortfall proceeds ($k) = ', format(B17, '.8g'), sep='')
print('Year-one receipts ($k) = ', format(B18, '.8g'), sep='')
