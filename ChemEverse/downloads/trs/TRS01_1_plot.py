from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 120.0  # Duration (s)
B2 = 0.2  # Extent rate (mol/s)
B3 = -50.0  # Reaction enthalpy (kJ/mol)
B4 = 120.0  # Capacity (kJ/K)
B5 = 1.0  # Conductance (kW/K)
B6 = -B2 * B3  # Thermal power (kW)
B7 = B4 / B5  # Time constant (s)
B8 = B6 / B5 * (1 - exp(-B1 / B7))  # Rise (K)
B9 = B5 * B8  # Final duty (kW)
B10 = B4 * B8  # Storage (kJ)
B11 = B6 * B1 - B10  # Jacket export (kJ)

print('Thermal power (kW) = ', format(B6, ".8g"), sep="")
print('Time constant (s) = ', format(B7, ".8g"), sep="")
print('Rise (K) = ', format(B8, ".8g"), sep="")
print('Final duty (kW) = ', format(B9, ".8g"), sep="")
print('Storage (kJ) = ', format(B10, ".8g"), sep="")
print('Jacket export (kJ) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = -B2 * B3
    B7 = B4 / B5
    B8 = B6 / B5 * (1 - exp(-B1 / B7))
    B9 = B5 * B8
    B10 = B4 * B8
    B11 = B6 * B1 - B10
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Duration (s)', 'Jacket export (kJ)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Duration (s)')
ax.set_ylabel('Jacket export (kJ)')
ax.set_title("TRS01 · Example 1")
ax.grid(alpha=0.2)
plt.show()
