from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 16  # Customer test (months)
B6 = 6  # Demonstration (months)
B7 = 4  # Supplier audit (months)
B8 = 9  # Site readiness (months)
B9 = 120  # Monthly burn ($k/month)
B10 = 1350  # Funds on hand ($k)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 1 <= B5 <= 24:
    raise ValueError("B5 must be between 1 and 24.")
if type(B6) not in (int, float) or not 1 <= B6 <= 18:
    raise ValueError("B6 must be between 1 and 18.")
if type(B7) not in (int, float) or not 0 <= B7 <= 10:
    raise ValueError("B7 must be between 0 and 10.")
if type(B8) not in (int, float) or not 1 <= B8 <= 24:
    raise ValueError("B8 must be between 1 and 24.")
if type(B9) not in (int, float) or not 10 <= B9 <= 350:
    raise ValueError("B9 must be between 10 and 350.")
if type(B10) not in (int, float) or not 100 <= B10 <= 3500:
    raise ValueError("B10 must be between 100 and 3500.")

B13 = B6 + B7  # Technical path (months)
B14 = max(B13, B8, B5)  # First shipment (months)
B15 = B14 - B5  # Buyer float (months)
B16 = B9 * B14  # Pre-release cost ($k)
B17 = max(0, B16 - B10)  # Funding gap ($k)

print('Technical path (months) = ', format(B13, '.8g'), sep='')
print('First shipment (months) = ', format(B14, '.8g'), sep='')
print('Buyer float (months) = ', format(B15, '.8g'), sep='')
print('Pre-release cost ($k) = ', format(B16, '.8g'), sep='')
print('Funding gap ($k) = ', format(B17, '.8g'), sep='')
