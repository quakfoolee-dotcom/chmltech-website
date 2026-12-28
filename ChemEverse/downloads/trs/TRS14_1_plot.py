from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 60.0  # Pulse length (s)
B2 = 5.0  # Power (kW)
B3 = 100.0  # Capacity (kJ/K)
B4 = 0.2  # Local share (1)
B5 = 1.0  # Exchange (kW/K)
B6 = B1 * B2  # Pulse energy (kJ)
B7 = B6 / B3  # Mean rise (K)
B8 = B4 * (1 - B4) * B3 / B5  # Exchange time (s)
B9 = B2 * (1 - B4) / B5  # Limiting contrast (K)
B10 = B9 * (1 - exp(-B1 / B8))  # Actual contrast (K)
B11 = B7 + (1 - B4) * B10  # Source-zone rise (K)

print('Pulse energy (kJ) = ', format(B6, ".8g"), sep="")
print('Mean rise (K) = ', format(B7, ".8g"), sep="")
print('Exchange time (s) = ', format(B8, ".8g"), sep="")
print('Limiting contrast (K) = ', format(B9, ".8g"), sep="")
print('Actual contrast (K) = ', format(B10, ".8g"), sep="")
print('Source-zone rise (K) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B1 * B2
    B7 = B6 / B3
    B8 = B4 * (1 - B4) * B3 / B5
    B9 = B2 * (1 - B4) / B5
    B10 = B9 * (1 - exp(-B1 / B8))
    B11 = B7 + (1 - B4) * B10
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Pulse length (s)', 'Source-zone rise (K)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Pulse length (s)')
ax.set_ylabel('Source-zone rise (K)')
ax.set_title("TRS14 · Example 1")
ax.grid(alpha=0.2)
plt.show()
