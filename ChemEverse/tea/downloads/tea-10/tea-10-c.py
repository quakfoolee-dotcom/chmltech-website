from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 52  # Net price ($/kg)
B6 = 45  # Shipments (t/y)
B7 = 8000  # Installed capital ($k)
B8 = 0.25  # Cash tax rate (fraction)
B9 = 255.616438356  # Working capital increase ($k)
B10 = 100  # Sustaining outlay ($k)
B11 = 0.1  # Real discount rate (fraction)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 25 <= B5 <= 100:
    raise ValueError("B5 must be between 25 and 100.")
if type(B6) not in (int, float) or not 10 <= B6 <= 108:
    raise ValueError("B6 must be between 10 and 108.")
if type(B7) not in (int, float) or not 2000 <= B7 <= 14000:
    raise ValueError("B7 must be between 2000 and 14000.")
if type(B8) not in (int, float) or not 0 <= B8 <= 0.45:
    raise ValueError("B8 must be between 0 and 0.45.")
if type(B9) not in (int, float) or not -500 <= B9 <= 800:
    raise ValueError("B9 must be between -500 and 800.")
if type(B10) not in (int, float) or not 0 <= B10 <= 400:
    raise ValueError("B10 must be between 0 and 400.")
if type(B11) not in (int, float) or not 0.01 <= B11 <= 0.3:
    raise ValueError("B11 must be between 0.01 and 0.3.")

B14 = B6 * (B5 - 18 / 0.675) - 1800  # Operating surplus ($k/y)
B15 = B7 / 10  # Depreciation ($k/y)
B16 = B14 - B15  # Operating income ($k/y)
B17 = max(0, B16) * B8  # Cash tax ($k/y)
B18 = B14 - B17 - B9 - B10  # Annual project cash ($k)
B19 = B18 / (1 + B11)  # Value one year earlier ($k)

print('Operating surplus ($k/y) = ', format(B14, '.8g'), sep='')
print('Depreciation ($k/y) = ', format(B15, '.8g'), sep='')
print('Operating income ($k/y) = ', format(B16, '.8g'), sep='')
print('Cash tax ($k/y) = ', format(B17, '.8g'), sep='')
print('Annual project cash ($k) = ', format(B18, '.8g'), sep='')
print('Value one year earlier ($k) = ', format(B19, '.8g'), sep='')
