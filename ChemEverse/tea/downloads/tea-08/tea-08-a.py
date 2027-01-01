from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 133.33333333333334  # Dry feed (t/y)
B6 = 15  # Materials ($/kg feed)
B7 = 10000  # Electricity (kWh/t feed)
B8 = 0.15  # Tariff ($/kWh)
B9 = 2  # Waste ratio (t/t feed)
B10 = 500  # Treatment ($/t waste)
B11 = 0.5  # Consumables ($/kg feed)
B12 = 1800  # Fixed burden ($k/y)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 30 <= B5 <= 200:
    raise ValueError("B5 must be between 30 and 200.")
if type(B6) not in (int, float) or not 5 <= B6 <= 25:
    raise ValueError("B6 must be between 5 and 25.")
if type(B7) not in (int, float) or not 1000 <= B7 <= 25000:
    raise ValueError("B7 must be between 1000 and 25000.")
if type(B8) not in (int, float) or not 0.05 <= B8 <= 0.4:
    raise ValueError("B8 must be between 0.05 and 0.4.")
if type(B9) not in (int, float) or not 0.1 <= B9 <= 5:
    raise ValueError("B9 must be between 0.1 and 5.")
if type(B10) not in (int, float) or not 50 <= B10 <= 900:
    raise ValueError("B10 must be between 50 and 900.")
if type(B11) not in (int, float) or not 0 <= B11 <= 2:
    raise ValueError("B11 must be between 0 and 2.")
if type(B12) not in (int, float) or not 800 <= B12 <= 3000:
    raise ValueError("B12 must be between 800 and 3000.")

B15 = B7 * B8 / 1000  # Electricity cost ($/kg feed)
B16 = B9 * B10 / 1000  # Disposal cost ($/kg feed)
B17 = B6 + B15 + B16 + B11  # Variable rate ($/kg feed)
B18 = B5 * B17  # Variable spend ($k/y)
B19 = B18 + B12  # Operating cost ($k/y)
B20 = B19 / B5  # Average cost ($/kg feed)

print('Electricity cost ($/kg feed) = ', format(B15, '.8g'), sep='')
print('Disposal cost ($/kg feed) = ', format(B16, '.8g'), sep='')
print('Variable rate ($/kg feed) = ', format(B17, '.8g'), sep='')
print('Variable spend ($k/y) = ', format(B18, '.8g'), sep='')
print('Operating cost ($k/y) = ', format(B19, '.8g'), sep='')
print('Average cost ($/kg feed) = ', format(B20, '.8g'), sep='')
