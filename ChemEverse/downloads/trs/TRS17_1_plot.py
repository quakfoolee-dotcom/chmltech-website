from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 30  # Half-width (mm)
B2 = 50  # Peak (kW/m³)
B3 = 1.5  # Conductivity (W/m K)
B4 = B1 / 1000  # Half-width (m)
B5 = 1000 * B2  # Peak (W/m³)
B6 = pi / (2 * B4)  # Wave number (1/m)
B7 = B5 / (B3 * B6 ** 2)  # Rise (K)
B8 = B6 * B7  # Gradient (K/m)
B9 = B3 * B8  # Flux (W/m²)

print('Half-width (m) = ', format(B4, ".8g"), sep="")
print('Peak (W/m³) = ', format(B5, ".8g"), sep="")
print('Wave number (1/m) = ', format(B6, ".8g"), sep="")
print('Rise (K) = ', format(B7, ".8g"), sep="")
print('Gradient (K/m) = ', format(B8, ".8g"), sep="")
print('Flux (W/m²) = ', format(B9, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B4 = B1 / 1000
    B5 = 1000 * B2
    B6 = pi / (2 * B4)
    B7 = B5 / (B3 * B6 ** 2)
    B8 = B6 * B7
    B9 = B3 * B8
    return B9
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Half-width (mm)', 'Flux (W/m²)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Half-width (mm)')
ax.set_ylabel('Flux (W/m²)')
ax.set_title("TRS17 · Example 1")
ax.grid(alpha=0.2)
plt.show()
