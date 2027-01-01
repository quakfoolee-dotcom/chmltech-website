from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 10  # Qualification lag (months)
B6 = 60  # Firm volume (t/y)
B7 = 90  # New account rate (t/y)
B8 = 60  # List price ($/kg)
B9 = 0.15  # Rebate (fraction)
B10 = 2  # Freight ($/kg)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 0 <= B5 <= 12:
    raise ValueError("B5 must be between 0 and 12.")
if type(B6) not in (int, float) or not 10 <= B6 <= 150:
    raise ValueError("B6 must be between 10 and 150.")
if type(B7) not in (int, float) or not 10 <= B7 <= 160:
    raise ValueError("B7 must be between 10 and 160.")
if type(B8) not in (int, float) or not 30 <= B8 <= 100:
    raise ValueError("B8 must be between 30 and 100.")
if type(B9) not in (int, float) or not 0 <= B9 <= 0.3:
    raise ValueError("B9 must be between 0 and 0.3.")
if type(B10) not in (int, float) or not 0 <= B10 <= 12:
    raise ValueError("B10 must be between 0 and 12.")

B13 = (12 - B5) / 12  # Trading share (fraction)
B14 = B6 + B13 * B7  # Qualified demand (t/y)
B15 = B8 * (1 - B9) - B10  # Netback ($/kg)
B16 = B14 * B15  # Plant revenue ($k/y)
B17 = B7 * (1 - B13) * B15  # First-year sales gap ($k/y)

print('Trading share (fraction) = ', format(B13, '.8g'), sep='')
print('Qualified demand (t/y) = ', format(B14, '.8g'), sep='')
print('Netback ($/kg) = ', format(B15, '.8g'), sep='')
print('Plant revenue ($k/y) = ', format(B16, '.8g'), sep='')
print('First-year sales gap ($k/y) = ', format(B17, '.8g'), sep='')
