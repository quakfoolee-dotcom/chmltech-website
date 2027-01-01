from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 0.4  # Debt share (fraction)
B6 = 8000  # Capital ($k)
B7 = 0.06  # Coupon (fraction)
B8 = -1015.616438356  # Available cash ($k/y)
B9 = 1.25  # Required coverage (times)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 0.05 <= B5 <= 0.8:
    raise ValueError("B5 must be between 0.05 and 0.8.")
if type(B6) not in (int, float) or not 2000 <= B6 <= 14000:
    raise ValueError("B6 must be between 2000 and 14000.")
if type(B7) not in (int, float) or not 0.01 <= B7 <= 0.18:
    raise ValueError("B7 must be between 0.01 and 0.18.")
if type(B8) not in (int, float) or not -1600 <= B8 <= 2600:
    raise ValueError("B8 must be between -1600 and 2600.")
if type(B9) not in (int, float) or not 1 <= B9 <= 2:
    raise ValueError("B9 must be between 1 and 2.")

B12 = B5 * B6  # Opening loan ($k)
B13 = B12 / 5  # Annual principal ($k/y)
B14 = B12 * B7  # First interest ($k/y)
B15 = B13 + B14  # First service ($k/y)
B16 = B8 / B15  # Signed DSCR (times)
B17 = max(0, B9 * B15 - B8)  # Covenant shortfall ($k/y)

print('Opening loan ($k) = ', format(B12, '.8g'), sep='')
print('Annual principal ($k/y) = ', format(B13, '.8g'), sep='')
print('First interest ($k/y) = ', format(B14, '.8g'), sep='')
print('First service ($k/y) = ', format(B15, '.8g'), sep='')
print('Signed DSCR (times) = ', format(B16, '.8g'), sep='')
print('Covenant shortfall ($k/y) = ', format(B17, '.8g'), sep='')
