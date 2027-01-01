from math import exp, log, log10, sqrt, pi

# B numbers match Excel. $ = CAD, $k = $1,000, US$k = US$1,000.
B5 = 0.55  # Sensitivity (fraction)
B6 = 0.55  # Specificity (fraction)
B7 = 0.4  # Prior success (fraction)
B8 = 4000  # Success gain ($k)
B9 = 3000  # Failure loss magnitude ($k)
B10 = 250  # Pilot expense ($k)
B11 = 100  # Delay cost ($k)

# Reject inputs outside the lesson model before calculating.
if type(B5) not in (int, float) or not 0.5 <= B5 <= 1:
    raise ValueError("B5 must be between 0.5 and 1.")
if type(B6) not in (int, float) or not 0.5 <= B6 <= 1:
    raise ValueError("B6 must be between 0.5 and 1.")
if type(B7) not in (int, float) or not 0.05 <= B7 <= 0.95:
    raise ValueError("B7 must be between 0.05 and 0.95.")
if type(B8) not in (int, float) or not 100 <= B8 <= 7000:
    raise ValueError("B8 must be between 100 and 7000.")
if type(B9) not in (int, float) or not 100 <= B9 <= 7000:
    raise ValueError("B9 must be between 100 and 7000.")
if type(B10) not in (int, float) or not 0 <= B10 <= 1500:
    raise ValueError("B10 must be between 0 and 1500.")
if type(B11) not in (int, float) or not 0 <= B11 <= 1800:
    raise ValueError("B11 must be between 0 and 1800.")

B14 = max(0, B7 * B8 - (1 - B7) * B9)  # Best immediate value ($k)
B15 = B7 * B5 * B8 - (1 - B7) * (1 - B6) * B9  # Positive branch contribution ($k)
B16 = B7 * (1 - B5) * B8 - (1 - B7) * B6 * B9  # Negative branch contribution ($k)
B17 = max(0, B15) + max(0, B16)  # Value with signal ($k)
B18 = B17 - B14  # Sample information value ($k)
B19 = B18 - B10 - B11  # Net pilot value ($k)

print('Best immediate value ($k) = ', format(B14, '.8g'), sep='')
print('Positive branch contribution ($k) = ', format(B15, '.8g'), sep='')
print('Negative branch contribution ($k) = ', format(B16, '.8g'), sep='')
print('Value with signal ($k) = ', format(B17, '.8g'), sep='')
print('Sample information value ($k) = ', format(B18, '.8g'), sep='')
print('Net pilot value ($k) = ', format(B19, '.8g'), sep='')
