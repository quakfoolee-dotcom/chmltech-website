from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 20.0  # Warming (K)
B2 = 300.0  # Reference T (K)
B3 = 60.0  # Activation (kJ/mol)
B4 = 0.02  # Reference k (1/min)
B5 = 10.0  # Time (min)
B6 = B2 + B1  # Hold T (K)
B7 = 1000 * B3 / 8.314  # Thermal parameter (K)
B8 = B7 * B1 / (B2 * B6)  # Log multiplier (1)
B9 = exp(B8)  # Multiplier (1)
B10 = B4 * B9  # Hold k (1/min)
B11 = 100 * (1 - exp(-B10 * B5))  # Conversion (%)

print('Hold T (K) = ', format(B6, ".8g"), sep="")
print('Thermal parameter (K) = ', format(B7, ".8g"), sep="")
print('Log multiplier (1) = ', format(B8, ".8g"), sep="")
print('Multiplier (1) = ', format(B9, ".8g"), sep="")
print('Hold k (1/min) = ', format(B10, ".8g"), sep="")
print('Conversion (%) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B2 + B1
    B7 = 1000 * B3 / 8.314
    B8 = B7 * B1 / (B2 * B6)
    B9 = exp(B8)
    B10 = B4 * B9
    B11 = 100 * (1 - exp(-B10 * B5))
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Warming (K)', 'Conversion (%)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Warming (K)')
ax.set_ylabel('Conversion (%)')
ax.set_title("TRS03 · Example 1")
ax.grid(alpha=0.2)
plt.show()
