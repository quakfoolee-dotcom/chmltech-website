from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.0  # Temperature gain (K)
B2 = 25.0  # Liquid mass (kg)
B3 = 4.0  # Specific heat (kJ/kg K)
B4 = 20.0  # Wall capacity (kJ/K)
B5 = 240.0  # Export (kJ)
B6 = 90.0  # Duration (s)
B7 = 60.0  # Heat per mole (kJ/mol)
B8 = B2 * B3  # Liquid capacity (kJ/K)
B9 = B8 + B4  # Combined capacity (kJ/K)
B10 = B9 * B1  # Storage (kJ)
B11 = B10 + B5  # Source energy (kJ)
B12 = B11 / B6  # Mean source (kW)
B13 = B11 / B7  # Extent (mol)

print('Liquid capacity (kJ/K) = ', format(B8, ".8g"), sep="")
print('Combined capacity (kJ/K) = ', format(B9, ".8g"), sep="")
print('Storage (kJ) = ', format(B10, ".8g"), sep="")
print('Source energy (kJ) = ', format(B11, ".8g"), sep="")
print('Mean source (kW) = ', format(B12, ".8g"), sep="")
print('Extent (mol) = ', format(B13, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B8 = B2 * B3
    B9 = B8 + B4
    B10 = B9 * B1
    B11 = B10 + B5
    B12 = B11 / B6
    B13 = B11 / B7
    return B13
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Temperature gain (K)', 'Extent (mol)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Temperature gain (K)')
ax.set_ylabel('Extent (mol)')
ax.set_title("TRS01 · Example 2")
ax.grid(alpha=0.2)
plt.show()
