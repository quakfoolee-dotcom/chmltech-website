from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 100.4  # Raw area (mW K)
B2 = 20.0  # Full width (K)
B3 = 0.02  # Offset (mW)
B4 = 10.0  # Ramp (K/min)
B5 = 12.0  # Mass (mg)
B6 = B2 * B3  # Background (mW K)
B7 = B1 - B6  # Corrected (mW K)
B8 = B4 / 60  # Ramp (K/s)
B9 = B7 / B8  # Energy (mJ)
B10 = B9 / 1000  # Energy (J)
B11 = 1000 * B10 / B5  # Magnitude (J/g)

print('Background (mW K) = ', format(B6, ".8g"), sep="")
print('Corrected (mW K) = ', format(B7, ".8g"), sep="")
print('Ramp (K/s) = ', format(B8, ".8g"), sep="")
print('Energy (mJ) = ', format(B9, ".8g"), sep="")
print('Energy (J) = ', format(B10, ".8g"), sep="")
print('Magnitude (J/g) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B2 * B3
    B7 = B1 - B6
    B8 = B4 / 60
    B9 = B7 / B8
    B10 = B9 / 1000
    B11 = 1000 * B10 / B5
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Raw area (mW K)', 'Magnitude (J/g)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Raw area (mW K)')
ax.set_ylabel('Magnitude (J/g)')
ax.set_title("TRS08 · Example 2")
ax.grid(alpha=0.2)
plt.show()
