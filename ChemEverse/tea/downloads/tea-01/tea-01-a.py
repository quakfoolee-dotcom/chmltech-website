from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 1.2  # Candidate dose (g/attempt)
B6 = 52  # Candidate price ($/kg)
B7 = 0.96  # Acceptance (fraction)
B8 = 2  # Reference dose (g/attempt)
B9 = 31  # Reference price ($/kg)
B10 = 0.95  # Reference acceptance (fraction)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 0.1 <= B5 <= 6:
    raise ValueError("B5 must be between 0.1 and 6.")
if type(B6) not in (int, float) or not 20 <= B6 <= 100:
    raise ValueError("B6 must be between 20 and 100.")
if type(B7) not in (int, float) or not 0.6 <= B7 <= 1:
    raise ValueError("B7 must be between 0.6 and 1.")
if type(B8) not in (int, float) or not 1 <= B8 <= 8:
    raise ValueError("B8 must be between 1 and 8.")
if type(B9) not in (int, float) or not 10 <= B9 <= 70:
    raise ValueError("B9 must be between 10 and 70.")
if type(B10) not in (int, float) or not 0.6 <= B10 <= 1:
    raise ValueError("B10 must be between 0.6 and 1.")

B13 = B5 / B7  # Effective dose (g/good part)
B14 = B13 * B6 / 1000  # Candidate spend ($/good part)
B15 = B8 * B9 / (1000 * B10)  # Incumbent spend ($/good part)
B16 = B15 - B14  # Saving ($/good part)
B17 = B15 * 1000 / B13  # Price ceiling ($/kg)

print('Effective dose (g/good part) = ', format(B13, '.8g'), sep='')
print('Candidate spend ($/good part) = ', format(B14, '.8g'), sep='')
print('Incumbent spend ($/good part) = ', format(B15, '.8g'), sep='')
print('Saving ($/good part) = ', format(B16, '.8g'), sep='')
print('Price ceiling ($/kg) = ', format(B17, '.8g'), sep='')
