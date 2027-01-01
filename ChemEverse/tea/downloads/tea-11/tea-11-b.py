from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 108  # Orders (t/y)
B6 = 0.8  # Availability (fraction)
B7 = 0.75  # Yield (fraction)
B8 = 0.9  # Acceptance (fraction)
B9 = 52  # Net price ($/kg)
B10 = 8000  # Capital ($k)
B11 = 0.1  # Real hurdle (fraction)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 30 <= B5 <= 160:
    raise ValueError("B5 must be between 30 and 160.")
if type(B6) not in (int, float) or not 0.5 <= B6 <= 1:
    raise ValueError("B6 must be between 0.5 and 1.")
if type(B7) not in (int, float) or not 0.5 <= B7 <= 0.95:
    raise ValueError("B7 must be between 0.5 and 0.95.")
if type(B8) not in (int, float) or not 0.6 <= B8 <= 1:
    raise ValueError("B8 must be between 0.6 and 1.")
if type(B9) not in (int, float) or not 35 <= B9 <= 90:
    raise ValueError("B9 must be between 35 and 90.")
if type(B10) not in (int, float) or not 2000 <= B10 <= 14000:
    raise ValueError("B10 must be between 2000 and 14000.")
if type(B11) not in (int, float) or not 0.01 <= B11 <= 0.25:
    raise ValueError("B11 must be between 0.01 and 0.25.")

B14 = 200 * B6 * B7 * B8  # Potential release (t/y)
B15 = min(B5, B14)  # Shipments (t/y)
B16 = B15 / (B7 * B8)  # Feed consumed (t/y)
B17 = B16 * 18 + 1800  # Cash costs ($k/y)
B18 = B15 * B9 - B17  # Operating surplus ($k/y)
B19 = B11 / (1 - (1 + B11) ** (-10))  # Capital recovery factor (1/y)
B20 = B10 * B19  # Capital recovery ($k/y)
B21 = (B17 + B20) / B15  # Required price ($/kg)
B22 = B18 - B20  # Annual excess ($k/y)

print('Potential release (t/y) = ', format(B14, '.8g'), sep='')
print('Shipments (t/y) = ', format(B15, '.8g'), sep='')
print('Feed consumed (t/y) = ', format(B16, '.8g'), sep='')
print('Cash costs ($k/y) = ', format(B17, '.8g'), sep='')
print('Operating surplus ($k/y) = ', format(B18, '.8g'), sep='')
print('Capital recovery factor (1/y) = ', format(B19, '.8g'), sep='')
print('Capital recovery ($k/y) = ', format(B20, '.8g'), sep='')
print('Required price ($/kg) = ', format(B21, '.8g'), sep='')
print('Annual excess ($k/y) = ', format(B22, '.8g'), sep='')
