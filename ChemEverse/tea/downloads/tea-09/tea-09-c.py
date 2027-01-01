from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 45  # Receivable days (d)
B6 = 1  # Ramp share (fraction)
B7 = 90  # Contract volume (t/y)
B8 = 52  # Net price ($/kg)
B9 = 20  # Inventory days (d)
B10 = 30  # Payable days (d)
B11 = 408.98630137  # Opening balance ($k)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 0 <= B5 <= 150:
    raise ValueError("B5 must be between 0 and 150.")
if type(B6) not in (int, float) or not 0.1 <= B6 <= 1:
    raise ValueError("B6 must be between 0.1 and 1.")
if type(B7) not in (int, float) or not 30 <= B7 <= 108:
    raise ValueError("B7 must be between 30 and 108.")
if type(B8) not in (int, float) or not 35 <= B8 <= 90:
    raise ValueError("B8 must be between 35 and 90.")
if type(B9) not in (int, float) or not 0 <= B9 <= 80:
    raise ValueError("B9 must be between 0 and 80.")
if type(B10) not in (int, float) or not 0 <= B10 <= 90:
    raise ValueError("B10 must be between 0 and 90.")
if type(B11) not in (int, float) or not 0 <= B11 <= 1200:
    raise ValueError("B11 must be between 0 and 1200.")

B14 = B7 * B6 * B8  # Annual revenue ($k/y)
B15 = B7 * B6 * 18 / 0.675  # Variable spend ($k/y)
B16 = B14 * B5 / 365  # Receivables ($k)
B17 = B15 * B9 / 365  # Inventory ($k)
B18 = B15 * B10 / 365  # Payables ($k)
B19 = B16 + B17 - B18  # Working capital ($k)
B20 = B19 - B11  # Cash absorbed ($k)
B21 = B14 - B15 - 1800 - B20  # Operating cash for year ($k)

print('Annual revenue ($k/y) = ', format(B14, '.8g'), sep='')
print('Variable spend ($k/y) = ', format(B15, '.8g'), sep='')
print('Receivables ($k) = ', format(B16, '.8g'), sep='')
print('Inventory ($k) = ', format(B17, '.8g'), sep='')
print('Payables ($k) = ', format(B18, '.8g'), sep='')
print('Working capital ($k) = ', format(B19, '.8g'), sep='')
print('Cash absorbed ($k) = ', format(B20, '.8g'), sep='')
print('Operating cash for year ($k) = ', format(B21, '.8g'), sep='')
