from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 66  # Customer price ($/kg)
B6 = 90  # Sales (t/y)
B7 = 18  # Feed cost ($/kg feed)
B8 = 0.9  # On-spec share (fraction)
B9 = 8000  # Proposed investment ($k)
B10 = 0.1  # Discount rate (fraction)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 40 <= B5 <= 95:
    raise ValueError("B5 must be between 40 and 95.")
if type(B6) not in (int, float) or not 60 <= B6 <= 108:
    raise ValueError("B6 must be between 60 and 108.")
if type(B7) not in (int, float) or not 10 <= B7 <= 20:
    raise ValueError("B7 must be between 10 and 20.")
if type(B8) not in (int, float) or not 0.8 <= B8 <= 1:
    raise ValueError("B8 must be between 0.8 and 1.")
if type(B9) not in (int, float) or not 3000 <= B9 <= 10000:
    raise ValueError("B9 must be between 3000 and 10000.")
if type(B10) not in (int, float) or not 0.04 <= B10 <= 0.15:
    raise ValueError("B10 must be between 0.04 and 0.15.")

B13 = B10 / (1 - (1 + B10) ** (-10))  # Recovery factor (1/y)
B14 = B6 * (B5 - B7 / (0.75 * B8)) - 1800  # Available surplus ($k/y)
B15 = B14 / B13  # Signed capital ceiling ($k)
B16 = B6 * B5 - 1800 - B9 * B13  # Feed budget ($k/y)
B17 = B6 / (160 * B8)  # Minimum capacity yield (fraction)
B18 = B6 * B7 / B8  # Burden at perfect yield ($k/y)
B19 = B16 - B18  # Best yield margin ($k/y)

print('Recovery factor (1/y) = ', format(B13, '.8g'), sep='')
print('Available surplus ($k/y) = ', format(B14, '.8g'), sep='')
print('Signed capital ceiling ($k) = ', format(B15, '.8g'), sep='')
print('Feed budget ($k/y) = ', format(B16, '.8g'), sep='')
print('Minimum capacity yield (fraction) = ', format(B17, '.8g'), sep='')
print('Burden at perfect yield ($k/y) = ', format(B18, '.8g'), sep='')
print('Best yield margin ($k/y) = ', format(B19, '.8g'), sep='')
