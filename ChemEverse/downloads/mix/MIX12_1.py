from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.3  # Fast fraction (–)
B2 = 70.0  # Slow time (s)
B3 = 10.0  # Fast time (s)
B4 = 25.0  # Sampling time (s)
B5 = B1 * B3 + (1 - B1) * B2  # Mean age at exit (s)
B6 = 2 * (B1 * B3 ** 2 + (1 - B1) * B2 ** 2)  # Raw second moment (s²)
B7 = B6 - B5 ** 2  # Time variance (s²)
B8 = B1 * (1 - exp(-B4 / B3))  # Fast contribution (–)
B9 = (1 - B1) * (1 - exp(-B4 / B2))  # Slow contribution (–)
B10 = 100 * (B8 + B9)  # Recovered tracer (%)

print('Mean age at exit (s) = ', format(B5, ".8g"), sep="")
print('Raw second moment (s²) = ', format(B6, ".8g"), sep="")
print('Time variance (s²) = ', format(B7, ".8g"), sep="")
print('Fast contribution (–) = ', format(B8, ".8g"), sep="")
print('Slow contribution (–) = ', format(B9, ".8g"), sep="")
print('Recovered tracer (%) = ', format(B10, ".8g"), sep="")
