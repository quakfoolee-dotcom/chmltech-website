from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 1  # Equivalent unit index (1)
B6 = 0.85  # Learning ratio (fraction)
B7 = 5000  # Repeatable cost ($k)
B8 = 2000  # Hardware floor ($k)
B9 = 1000  # One-time charge ($k)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 1 <= B5 <= 32:
    raise ValueError("B5 must be between 1 and 32.")
if type(B6) not in (int, float) or not 0.65 <= B6 <= 1:
    raise ValueError("B6 must be between 0.65 and 1.")
if type(B7) not in (int, float) or not 1000 <= B7 <= 9000:
    raise ValueError("B7 must be between 1000 and 9000.")
if type(B8) not in (int, float) or not 0 <= B8 <= 5000:
    raise ValueError("B8 must be between 0 and 5000.")
if type(B9) not in (int, float) or not 0 <= B9 <= 2500:
    raise ValueError("B9 must be between 0 and 2500.")

B12 = log(B6) / log(2)  # Learning exponent (1)
B13 = B5 ** B12  # Remaining fraction (1)
B14 = B7 * B13  # Repeatable amount ($k)
B15 = B8 + B14 + B9  # Unit investment ($k)
B16 = B7 - B14  # Learning saving ($k)

print('Learning exponent (1) = ', format(B12, '.8g'), sep='')
print('Remaining fraction (1) = ', format(B13, '.8g'), sep='')
print('Repeatable amount ($k) = ', format(B14, '.8g'), sep='')
print('Unit investment ($k) = ', format(B15, '.8g'), sep='')
print('Learning saving ($k) = ', format(B16, '.8g'), sep='')
