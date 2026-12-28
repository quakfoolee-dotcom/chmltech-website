from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5000.0  # Source density (W/m³)
B2 = 20.0  # Half thickness (mm)
B3 = 0.4  # Conductivity (W/m K)
B4 = 200.0  # Film coefficient (W/m² K)
B5 = 5.0  # Scale (K)
B6 = B2 / 1000  # Length (m)
B7 = B4 * B6 / B3  # Bi (1)
B8 = B1 * B6 ** 2 / (B3 * B5)  # Slab δ (1)
B9 = B8 / B7  # Uniform parameter (1)
B10 = exp(-1)  # Uniform maximum (1)
B11 = B9 / B10  # Relative load (1)

print('Length (m) = ', format(B6, ".8g"), sep="")
print('Bi (1) = ', format(B7, ".8g"), sep="")
print('Slab δ (1) = ', format(B8, ".8g"), sep="")
print('Uniform parameter (1) = ', format(B9, ".8g"), sep="")
print('Uniform maximum (1) = ', format(B10, ".8g"), sep="")
print('Relative load (1) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B2 / 1000
    B7 = B4 * B6 / B3
    B8 = B1 * B6 ** 2 / (B3 * B5)
    B9 = B8 / B7
    B10 = exp(-1)
    B11 = B9 / B10
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Source density (W/m³)', 'Relative load (1)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Source density (W/m³)')
ax.set_ylabel('Relative load (1)')
ax.set_title("TRS05 · Example 2")
ax.grid(alpha=0.2)
plt.show()
