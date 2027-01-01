from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 0.15  # Grid intensity (t CO₂e/MWh)
B6 = 1  # Reference electricity use (MWh/t)
B7 = 2.2  # New electricity use (MWh/t)
B8 = 1000  # Reference cost ($/t)
B9 = 1120  # New cost ($/t)
B10 = 100  # Carbon value ($/t CO₂e)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 0.02 <= B5 <= 0.7:
    raise ValueError("B5 must be between 0.02 and 0.7.")
if type(B6) not in (int, float) or not 0.5 <= B6 <= 2:
    raise ValueError("B6 must be between 0.5 and 2.")
if type(B7) not in (int, float) or not 2 <= B7 <= 4:
    raise ValueError("B7 must be between 2 and 4.")
if type(B8) not in (int, float) or not 500 <= B8 <= 1800:
    raise ValueError("B8 must be between 500 and 1800.")
if type(B9) not in (int, float) or not 600 <= B9 <= 2200:
    raise ValueError("B9 must be between 600 and 2200.")
if type(B10) not in (int, float) or not 0 <= B10 <= 500:
    raise ValueError("B10 must be between 0 and 500.")

B13 = 4 + B6 * B5  # Reference footprint (t CO₂e/t)
B14 = 1 + B7 * B5  # New footprint (t CO₂e/t)
B15 = B13 - B14  # Avoided emissions (t CO₂e/t)
B16 = B9 - B8  # Incremental cost ($/t)
B17 = B16 / B15  # Abatement cost ($/t CO₂e)
B18 = B10 * B15 - B16  # Net carbon benefit ($/t)

print('Reference footprint (t CO₂e/t) = ', format(B13, '.8g'), sep='')
print('New footprint (t CO₂e/t) = ', format(B14, '.8g'), sep='')
print('Avoided emissions (t CO₂e/t) = ', format(B15, '.8g'), sep='')
print('Incremental cost ($/t) = ', format(B16, '.8g'), sep='')
print('Abatement cost ($/t CO₂e) = ', format(B17, '.8g'), sep='')
print('Net carbon benefit ($/t) = ', format(B18, '.8g'), sep='')
