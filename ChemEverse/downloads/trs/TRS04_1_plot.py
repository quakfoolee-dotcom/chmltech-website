from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 20.0  # Excess (K)
B2 = 2.0  # Baseline (kW)
B3 = 0.08  # Log slope (1/K)
B4 = 0.5  # Conductance (kW/K)
B5 = 100.0  # Capacity (kJ/K)
B6 = B2 * exp(B3 * B1)  # Source (kW)
B7 = B4 * B1  # Removal (kW)
B8 = B6 - B7  # Net (kW)
B9 = 60 * B8 / B5  # Drift (K/min)
B10 = B3 * B6 - B4  # Net slope (kW/K)
B11 = B10 / B5  # Local growth (1/s)

print('Source (kW) = ', format(B6, ".8g"), sep="")
print('Removal (kW) = ', format(B7, ".8g"), sep="")
print('Net (kW) = ', format(B8, ".8g"), sep="")
print('Drift (K/min) = ', format(B9, ".8g"), sep="")
print('Net slope (kW/K) = ', format(B10, ".8g"), sep="")
print('Local growth (1/s) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B2 * exp(B3 * B1)
    B7 = B4 * B1
    B8 = B6 - B7
    B9 = 60 * B8 / B5
    B10 = B3 * B6 - B4
    B11 = B10 / B5
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Excess (K)', 'Local growth (1/s)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Excess (K)')
ax.set_ylabel('Local growth (1/s)')
ax.set_title("TRS04 · Example 1")
ax.grid(alpha=0.2)
plt.show()
