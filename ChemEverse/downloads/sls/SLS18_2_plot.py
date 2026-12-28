from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5.0  # Forecast (DV)
B2 = 0.05  # Log SD (1)
B3 = 0.672666667  # Clearance (1/DV)
B4 = -0.042444444  # Offset (1)
B5 = B1 - 2  # Centered dose (DV)
B6 = 1 / 9 + B5 ** 2 / 15  # Leverage (1)
B7 = B2 * sqrt(1 + B6)  # Prediction SD (1)
B8 = B4 - B3 * B1  # Log median (1)
B9 = B8 + 1.96 * B7  # Upper log endpoint (1)
B10 = 100 * exp(B9)  # Upper residue (%)

print('Centered dose (DV) = ', format(B5, ".8g"), sep="")
print('Leverage (1) = ', format(B6, ".8g"), sep="")
print('Prediction SD (1) = ', format(B7, ".8g"), sep="")
print('Log median (1) = ', format(B8, ".8g"), sep="")
print('Upper log endpoint (1) = ', format(B9, ".8g"), sep="")
print('Upper residue (%) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B1 - 2
    B6 = 1 / 9 + B5 ** 2 / 15
    B7 = B2 * sqrt(1 + B6)
    B8 = B4 - B3 * B1
    B9 = B8 + 1.96 * B7
    B10 = 100 * exp(B9)
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Forecast (DV)', 'Upper residue (%)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Forecast (DV)')
ax.set_ylabel('Upper residue (%)')
ax.set_title("SLS18 · Example 2")
ax.grid(alpha=0.2)
plt.show()
