from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 12  # Assay 1 (mg/L)
B2 = 18  # Assay 2 (mg/L)
B3 = 2  # SD 1 (mg/L)
B4 = 4  # SD 2 (mg/L)
B5 = 17  # Upper limit (mg/L)
B6 = B4 ** 2 / (B3 ** 2 + B4 ** 2)  # Share 1
B7 = B6 * B1 + (1 - B6) * B2  # Pooled mean (mg/L)
B8 = 1 / sqrt(1 / B3 ** 2 + 1 / B4 ** 2)  # Pooled SE (mg/L)
B9 = B7 - 1.96 * B8  # Lower endpoint (mg/L)
B10 = B7 + 1.96 * B8  # Upper endpoint (mg/L)
B11 = B5 - B10  # Limit margin (mg/L)

print('Share 1 = ', format(B6, ".8g"), sep="")
print('Pooled mean (mg/L) = ', format(B7, ".8g"), sep="")
print('Pooled SE (mg/L) = ', format(B8, ".8g"), sep="")
print('Lower endpoint (mg/L) = ', format(B9, ".8g"), sep="")
print('Upper endpoint (mg/L) = ', format(B10, ".8g"), sep="")
print('Limit margin (mg/L) = ', format(B11, ".8g"), sep="")
