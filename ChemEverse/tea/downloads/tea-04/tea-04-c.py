from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 0.8  # Availability (fraction)
B6 = 135  # Orders (t/y)
B7 = 200  # Dry nameplate (t/y)
B8 = 0.75  # Dry product yield (fraction)
B9 = 0.9  # On-spec share (fraction)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 0.4 <= B5 <= 1:
    raise ValueError("B5 must be between 0.4 and 1.")
if type(B6) not in (int, float) or not 20 <= B6 <= 180:
    raise ValueError("B6 must be between 20 and 180.")
if type(B7) not in (int, float) or not 100 <= B7 <= 300:
    raise ValueError("B7 must be between 100 and 300.")
if type(B8) not in (int, float) or not 0.4 <= B8 <= 0.98:
    raise ValueError("B8 must be between 0.4 and 0.98.")
if type(B9) not in (int, float) or not 0.6 <= B9 <= 1:
    raise ValueError("B9 must be between 0.6 and 1.")

B12 = B7 * B5 * B8 * B9  # Saleable capacity (t/y)
B13 = min(B12, B6)  # Shipments (t/y)
B14 = B13 / (B8 * B9)  # Dry feed used (t/y)
B15 = B14 * (1 - B8)  # Process loss (t/y)
B16 = B14 * B8 * (1 - B9)  # Off-spec solids (t/y)
B17 = B7 * B5 - B14  # Idle feed capacity (t/y)

print('Saleable capacity (t/y) = ', format(B12, '.8g'), sep='')
print('Shipments (t/y) = ', format(B13, '.8g'), sep='')
print('Dry feed used (t/y) = ', format(B14, '.8g'), sep='')
print('Process loss (t/y) = ', format(B15, '.8g'), sep='')
print('Off-spec solids (t/y) = ', format(B16, '.8g'), sep='')
print('Idle feed capacity (t/y) = ', format(B17, '.8g'), sep='')
