from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1200.0  # Speed (rpm)
B2 = 5.0  # Feed (m³/h)
B3 = 13.195  # Volume (L)
B4 = 1.5  # Viscosity (mPa s)
B5 = 1500.0  # Density excess (kg/m³)
B6 = 6.0  # Diameter (μm)
B7 = pi * B1 / 30  # Angular speed (rad/s)
B8 = 3.6 * B3 / B2  # Residence (s)
B9 = B5 * B6 ** 2 * B7 ** 2 / (18000000000 * B4)  # Rate (1/s)
B10 = B8 * B9  # Drift number
B11 = 100 * min(1, (1 - exp(-2 * B10)) / 0.84)  # Capture (%)
B12 = B6 * sqrt(-log(0.58) / (2 * B10))  # Cut (μm)

print('Angular speed (rad/s) = ', format(B7, ".8g"), sep="")
print('Residence (s) = ', format(B8, ".8g"), sep="")
print('Rate (1/s) = ', format(B9, ".8g"), sep="")
print('Drift number = ', format(B10, ".8g"), sep="")
print('Capture (%) = ', format(B11, ".8g"), sep="")
print('Cut (μm) = ', format(B12, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B7 = pi * B1 / 30
    B8 = 3.6 * B3 / B2
    B9 = B5 * B6 ** 2 * B7 ** 2 / (18000000000 * B4)
    B10 = B8 * B9
    B11 = 100 * min(1, (1 - exp(-2 * B10)) / 0.84)
    B12 = B6 * sqrt(-log(0.58) / (2 * B10))
    return B12
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Speed (rpm)', 'Cut (μm)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Speed (rpm)')
ax.set_ylabel('Cut (μm)')
ax.set_title("SLS09 · Example 1")
ax.grid(alpha=0.2)
plt.show()
