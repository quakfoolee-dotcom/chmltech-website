from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 0.05  # Inlet solids (fraction)
B6 = 40  # Dry throughput (kg/h)
B7 = 0.04  # Powder water (fraction)
B8 = 0.55  # Capacity exponent (1)
B9 = 800  # Reference cost ($k)
B10 = 250  # Isolated outage (h/y)
B11 = 45  # Lost margin ($/kg dry)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 0.02 <= B5 <= 0.3:
    raise ValueError("B5 must be between 0.02 and 0.3.")
if type(B6) not in (int, float) or not 10 <= B6 <= 90:
    raise ValueError("B6 must be between 10 and 90.")
if type(B7) not in (int, float) or not 0 <= B7 <= 0.15:
    raise ValueError("B7 must be between 0 and 0.15.")
if type(B8) not in (int, float) or not 0.4 <= B8 <= 1:
    raise ValueError("B8 must be between 0.4 and 1.")
if type(B9) not in (int, float) or not 200 <= B9 <= 1500:
    raise ValueError("B9 must be between 200 and 1500.")
if type(B10) not in (int, float) or not 0 <= B10 <= 500:
    raise ValueError("B10 must be between 0 and 500.")
if type(B11) not in (int, float) or not 5 <= B11 <= 120:
    raise ValueError("B11 must be between 5 and 120.")

B14 = B6 / B5 - B6 / (1 - B7)  # Evaporation load (kg/h)
B15 = B9 * (B14 / 500) ** B8  # One dryer ($k)
B16 = 4 * B9 * (B14 / 2000) ** B8  # Four dryers ($k)
B17 = B16 - B15  # Installed premium ($k)
B18 = 0.75 * B10 * B6 * B11 / 1000  # Avoided outage loss ($k/y)
B19 = B18 - B17 * 0.1 / (1 - 1.1 ** (-10))  # Annual advantage ($k/y)

print('Evaporation load (kg/h) = ', format(B14, '.8g'), sep='')
print('One dryer ($k) = ', format(B15, '.8g'), sep='')
print('Four dryers ($k) = ', format(B16, '.8g'), sep='')
print('Installed premium ($k) = ', format(B17, '.8g'), sep='')
print('Avoided outage loss ($k/y) = ', format(B18, '.8g'), sep='')
print('Annual advantage ($k/y) = ', format(B19, '.8g'), sep='')
