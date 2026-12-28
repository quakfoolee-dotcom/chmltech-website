from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5.0  # Capacity ratio (–)
B2 = 0.67  # Cost exponent (–)
B3 = 0.63  # Utilization (–)
B4 = 10.9  # Annual discount rate (%)
B5 = 2 * B1 ** B2  # Installed cost (M CAD)
B6 = 1000 * B1 * B3  # Saleable output (t/y)
B7 = B6 * 0.00045  # Annual contribution (M CAD/y)
B8 = (1 - (1 + B4 / 100) ** (-10)) / (B4 / 100)  # Present worth factor (y)
B9 = B7 * B8  # Discounted contribution (M CAD)
B10 = B9 / B5  # Benefit to cost ratio (–)

print('Installed cost (M CAD) = ', format(B5, ".8g"), sep="")
print('Saleable output (t/y) = ', format(B6, ".8g"), sep="")
print('Annual contribution (M CAD/y) = ', format(B7, ".8g"), sep="")
print('Present worth factor (y) = ', format(B8, ".8g"), sep="")
print('Discounted contribution (M CAD) = ', format(B9, ".8g"), sep="")
print('Benefit to cost ratio (–) = ', format(B10, ".8g"), sep="")
