from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1.5  # Rise (K)
B2 = 600.0  # Capacity (J/K)
B3 = 30.0  # Interval (s)
B4 = 24.0  # Mean jacket (W)
B5 = 4.0  # Stirring (W)
B6 = B1 * B2  # Inventory gain (J)
B7 = B3 * B4  # Jacket energy (J)
B8 = B6 + B7  # Combined source (J)
B9 = B3 * B5  # Mixer energy (J)
B10 = (B8 - B9) / 1000  # Other energy (kJ)
B11 = 1000 * B10 / B3  # Other power (W)

print('Inventory gain (J) = ', format(B6, ".8g"), sep="")
print('Jacket energy (J) = ', format(B7, ".8g"), sep="")
print('Combined source (J) = ', format(B8, ".8g"), sep="")
print('Mixer energy (J) = ', format(B9, ".8g"), sep="")
print('Other energy (kJ) = ', format(B10, ".8g"), sep="")
print('Other power (W) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B1 * B2
    B7 = B3 * B4
    B8 = B6 + B7
    B9 = B3 * B5
    B10 = (B8 - B9) / 1000
    B11 = 1000 * B10 / B3
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Rise (K)', 'Other power (W)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Rise (K)')
ax.set_ylabel('Other power (W)')
ax.set_title("TRS06 · Example 2")
ax.grid(alpha=0.2)
plt.show()
