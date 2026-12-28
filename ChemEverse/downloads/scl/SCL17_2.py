from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 11.0  # Required output (t/h)
B2 = 6.4  # Train rating (t/h)
B3 = 0.791  # Train availability (–)
B4 = 0.915  # Shared service availability (–)
B5 = 4 * B2  # Installed capacity (t/h)
B6 = 3 * B2  # One train down (t/h)
B7 = 4 * B3  # Mean active trains (–)
B8 = B7 * B2  # Conditional output (t/h)
B9 = B8 * B4  # Calendar capacity (t/h)
B10 = B9 / B1  # Mean capacity coverage (–)

print('Installed capacity (t/h) = ', format(B5, ".8g"), sep="")
print('One train down (t/h) = ', format(B6, ".8g"), sep="")
print('Mean active trains (–) = ', format(B7, ".8g"), sep="")
print('Conditional output (t/h) = ', format(B8, ".8g"), sep="")
print('Calendar capacity (t/h) = ', format(B9, ".8g"), sep="")
print('Mean capacity coverage (–) = ', format(B10, ".8g"), sep="")
