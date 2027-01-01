from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 82  # Net price ($/kg)
B6 = 108  # Orders (t/y)
B7 = 0  # Lost selling time (y)
B8 = 60  # Toll price ($/kg)
B9 = 8000  # Plant capital ($k)
B10 = 1170  # Demo continuation PV ($k)
B11 = 350  # Demo and delay cost ($k)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 38 <= B5 <= 95:
    raise ValueError("B5 must be between 38 and 95.")
if type(B6) not in (int, float) or not 20 <= B6 <= 108:
    raise ValueError("B6 must be between 20 and 108.")
if type(B7) not in (int, float) or not 0 <= B7 <= 5:
    raise ValueError("B7 must be between 0 and 5.")
if type(B8) not in (int, float) or not 30 <= B8 <= 65:
    raise ValueError("B8 must be between 30 and 65.")
if type(B9) not in (int, float) or not 2000 <= B9 <= 14000:
    raise ValueError("B9 must be between 2000 and 14000.")
if type(B10) not in (int, float) or not 0 <= B10 <= 4000:
    raise ValueError("B10 must be between 0 and 4000.")
if type(B11) not in (int, float) or not 50 <= B11 <= 1800:
    raise ValueError("B11 must be between 50 and 1800.")

B14 = (1 - 1.1 ** (-10)) / 0.1  # Full annuity (y)
B15 = B14 - (1 - 1.1 ** (-B7)) / 0.1  # Sales annuity (y)
B16 = B15 * B6 * (B5 - 18 / 0.675) - 1800 * B14 - B9  # Build NPV ($k)
B17 = B15 * (B6 * B5 - max(60, B6) * B8) - 150 * B14  # Toll NPV ($k)
B18 = B10 - B11  # Staged demo NPV ($k)
B19 = max(0, B17, B18)  # Best alternative ($k)
B20 = B16 - B19  # Build advantage ($k)

print('Full annuity (y) = ', format(B14, '.8g'), sep='')
print('Sales annuity (y) = ', format(B15, '.8g'), sep='')
print('Build NPV ($k) = ', format(B16, '.8g'), sep='')
print('Toll NPV ($k) = ', format(B17, '.8g'), sep='')
print('Staged demo NPV ($k) = ', format(B18, '.8g'), sep='')
print('Best alternative ($k) = ', format(B19, '.8g'), sep='')
print('Build advantage ($k) = ', format(B20, '.8g'), sep='')
