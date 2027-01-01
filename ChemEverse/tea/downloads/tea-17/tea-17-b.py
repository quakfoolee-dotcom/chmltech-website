from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 150  # Sales (t/y)
B6 = 52  # Net price ($/kg)
B7 = 42  # All-in toll rate ($/kg sold)
B8 = 60  # Minimum bill (t/y)
B9 = 0.08  # Royalty (fraction)
B10 = 8000  # Owned plant ($k)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 10 <= B5 <= 180:
    raise ValueError("B5 must be between 10 and 180.")
if type(B6) not in (int, float) or not 40 <= B6 <= 90:
    raise ValueError("B6 must be between 40 and 90.")
if type(B7) not in (int, float) or not 25 <= B7 <= 65:
    raise ValueError("B7 must be between 25 and 65.")
if type(B8) not in (int, float) or not 0 <= B8 <= 130:
    raise ValueError("B8 must be between 0 and 130.")
if type(B9) not in (int, float) or not 0.01 <= B9 <= 0.2:
    raise ValueError("B9 must be between 0.01 and 0.2.")
if type(B10) not in (int, float) or not 2000 <= B10 <= 12000:
    raise ValueError("B10 must be between 2000 and 12000.")

B13 = B5 * (B6 - 18 / 0.675) - 1800 - B10 * 0.1 / (1 - 1.1 ** (-10))  # Owned annual value ($k/y)
B14 = B5 * B6 - max(B5, B8) * B7 - 150  # Toll annual value ($k/y)
B15 = B5 * B6 * B9 - 70  # Licence annual value ($k/y)
B16 = B13 * 0.5 - 50  # Sponsor JV value ($k/y)
B17 = max(0, B13, B14, B15, B16)  # Best annual value ($k/y)
B18 = B13 - B17  # Ownership gap ($k/y)

print('Owned annual value ($k/y) = ', format(B13, '.8g'), sep='')
print('Toll annual value ($k/y) = ', format(B14, '.8g'), sep='')
print('Licence annual value ($k/y) = ', format(B15, '.8g'), sep='')
print('Sponsor JV value ($k/y) = ', format(B16, '.8g'), sep='')
print('Best annual value ($k/y) = ', format(B17, '.8g'), sep='')
print('Ownership gap ($k/y) = ', format(B18, '.8g'), sep='')
