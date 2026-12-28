from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 25  # Observed (K)
B2 = 20  # Median (K)
B3 = 0.25  # Latent log SD
B4 = 0.1  # Sensor log SD
B5 = B1 / B2  # Ratio
B6 = log(B5)  # Log error
B7 = B6 / B3  # Latent score
B8 = B3 ** 2 + B4 ** 2  # Total log variance
B9 = sqrt(B8)  # Predictive log SD
B10 = B6 / B9  # Predictive score

print('Ratio = ', format(B5, ".8g"), sep="")
print('Log error = ', format(B6, ".8g"), sep="")
print('Latent score = ', format(B7, ".8g"), sep="")
print('Total log variance = ', format(B8, ".8g"), sep="")
print('Predictive log SD = ', format(B9, ".8g"), sep="")
print('Predictive score = ', format(B10, ".8g"), sep="")
