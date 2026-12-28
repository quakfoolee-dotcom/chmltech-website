from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 40.0  # Span (K)
B2 = 0.05  # Log sensitivity (1/K)
B3 = 0.02  # Initial coefficient (1/min)
B4 = B1 * B2  # Feedback number (1)
B5 = max(0, 1 - 1 / B4)  # Peak conversion (1)
B6 = B1 * B5  # Peak rise (K)
B7 = B1 * B3  # Initial heating (K/min)
B8 = (1 - B5) * exp(B4 * B5)  # Peak multiplier (1)
B9 = B7 * B8  # Peak heating (K/min)

print('Feedback number (1) = ', format(B4, ".8g"), sep="")
print('Peak conversion (1) = ', format(B5, ".8g"), sep="")
print('Peak rise (K) = ', format(B6, ".8g"), sep="")
print('Initial heating (K/min) = ', format(B7, ".8g"), sep="")
print('Peak multiplier (1) = ', format(B8, ".8g"), sep="")
print('Peak heating (K/min) = ', format(B9, ".8g"), sep="")
