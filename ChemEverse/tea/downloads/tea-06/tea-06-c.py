from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 1.25  # Conversion (CAD/USD)
B6 = 2000  # Quote (US$k)
B7 = 1.2  # Index ratio (1)
B8 = 2  # Installed factor (1)
B9 = 1800  # Site services ($k)
B10 = 0.15  # Contingency (fraction)
B11 = 300  # Owner cost ($k)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 1 <= B5 <= 1.8:
    raise ValueError("B5 must be between 1 and 1.8.")
if type(B6) not in (int, float) or not 500 <= B6 <= 4000:
    raise ValueError("B6 must be between 500 and 4000.")
if type(B7) not in (int, float) or not 0.8 <= B7 <= 1.6:
    raise ValueError("B7 must be between 0.8 and 1.6.")
if type(B8) not in (int, float) or not 1 <= B8 <= 3:
    raise ValueError("B8 must be between 1 and 3.")
if type(B9) not in (int, float) or not 0 <= B9 <= 3000:
    raise ValueError("B9 must be between 0 and 3000.")
if type(B10) not in (int, float) or not 0 <= B10 <= 0.4:
    raise ValueError("B10 must be between 0 and 0.4.")
if type(B11) not in (int, float) or not 0 <= B11 <= 1000:
    raise ValueError("B11 must be between 0 and 1000.")

B14 = B6 * B7 * B5  # Updated purchase ($k)
B15 = B14 * B8  # Installed process ($k)
B16 = B15 + B9  # Estimated field cost ($k)
B17 = B16 * B10  # Contingency ($k)
B18 = B16 + B17 + B11  # Initial investment ($k)

print('Updated purchase ($k) = ', format(B14, '.8g'), sep='')
print('Installed process ($k) = ', format(B15, '.8g'), sep='')
print('Estimated field cost ($k) = ', format(B16, '.8g'), sep='')
print('Contingency ($k) = ', format(B17, '.8g'), sep='')
print('Initial investment ($k) = ', format(B18, '.8g'), sep='')
