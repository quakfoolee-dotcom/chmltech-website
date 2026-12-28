from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 80  # Cluster diameter (µm)
B2 = 20  # Primary diameter (µm)
B3 = 2  # Dimension
B4 = 1650  # Contrast (kg/m³)
B5 = B1 / B2  # Size ratio
B6 = B5 ** B3  # Primary count
B7 = B6 / B5 ** 3  # Mineral fraction
B8 = B4 * B7  # Cluster contrast (kg/m³)
B9 = B1 / 1000000  # Diameter (m)
B10 = 1000 * 9.81 * B8 * B9 ** 2 / (18 * 0.002)  # Slip (mm/s)

print('Size ratio = ', format(B5, ".8g"), sep="")
print('Primary count = ', format(B6, ".8g"), sep="")
print('Mineral fraction = ', format(B7, ".8g"), sep="")
print('Cluster contrast (kg/m³) = ', format(B8, ".8g"), sep="")
print('Diameter (m) = ', format(B9, ".8g"), sep="")
print('Slip (mm/s) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B1 / B2
    B6 = B5 ** B3
    B7 = B6 / B5 ** 3
    B8 = B4 * B7
    B9 = B1 / 1000000
    B10 = 1000 * 9.81 * B8 * B9 ** 2 / (18 * 0.002)
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Cluster diameter (µm)', 'Slip (mm/s)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Cluster diameter (µm)')
ax.set_ylabel('Slip (mm/s)')
ax.set_title("SLS04 · Example 2")
ax.grid(alpha=0.2)
plt.show()
