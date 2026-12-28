from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 9  # Positive fraction (flux)
B2 = 3  # Negative fraction (flux)
B3 = 16  # Runs per fraction
B4 = 2  # Run SD (flux)
B5 = 4  # Required effect (flux)
B6 = (B1 - B2) / 2  # Partner (flux)
B7 = B1 - B6  # Pressure effect (flux)
B8 = 2 * B4 / sqrt(B3)  # One contrast SE (flux)
B9 = B8 / sqrt(2)  # Recovered effect SE (flux)
B10 = B7 - 1.96 * B9  # Lower endpoint (flux)
B11 = B10 - B5  # Clearance (flux)

print('Partner (flux) = ', format(B6, ".8g"), sep="")
print('Pressure effect (flux) = ', format(B7, ".8g"), sep="")
print('One contrast SE (flux) = ', format(B8, ".8g"), sep="")
print('Recovered effect SE (flux) = ', format(B9, ".8g"), sep="")
print('Lower endpoint (flux) = ', format(B10, ".8g"), sep="")
print('Clearance (flux) = ', format(B11, ".8g"), sep="")
