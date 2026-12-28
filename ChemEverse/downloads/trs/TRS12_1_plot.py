from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.0  # Feed (mol/min)
B2 = 20.0  # Time (min)
B3 = 0.1  # Rate (1/min)
B4 = 40.0  # Initial capacity (kJ/K)
B5 = 40.0  # Heat release (kJ/mol)
B6 = 25.0  # Process temperature (°C)
B7 = B1 * B2  # Delivered (mol)
B8 = B1 / B3 * (1 - exp(-B3 * B2))  # Residual (mol)
B9 = B4 + 0.5 * B7  # Capacity (kJ/K)
B10 = B5 * B8  # Remaining heat (kJ)
B11 = B10 / B9  # Rise (K)
B12 = B6 + B11  # Endpoint (°C)

print('Delivered (mol) = ', format(B7, ".8g"), sep="")
print('Residual (mol) = ', format(B8, ".8g"), sep="")
print('Capacity (kJ/K) = ', format(B9, ".8g"), sep="")
print('Remaining heat (kJ) = ', format(B10, ".8g"), sep="")
print('Rise (K) = ', format(B11, ".8g"), sep="")
print('Endpoint (°C) = ', format(B12, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B7 = B1 * B2
    B8 = B1 / B3 * (1 - exp(-B3 * B2))
    B9 = B4 + 0.5 * B7
    B10 = B5 * B8
    B11 = B10 / B9
    B12 = B6 + B11
    return B12
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Feed (mol/min)', 'Endpoint (°C)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Feed (mol/min)')
ax.set_ylabel('Endpoint (°C)')
ax.set_title("TRS12 · Example 1")
ax.grid(alpha=0.2)
plt.show()
