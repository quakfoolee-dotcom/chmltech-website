from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1.0  # Velocity (m/s)
B2 = 0.5  # Gap (mm)
B3 = 10.0  # Width (m)
B4 = 0.5  # Length (m)
B5 = 2.0  # Viscosity (mPa s)
B6 = 0.65  # Efficiency
B7 = B2 / 1000  # Gap (m)
B8 = B7 * B3  # Flow area (m²)
B9 = B1 * B8  # Flow (m³/s)
B10 = 12 * B5 * B4 * B1 / (1000 * B7 ** 2)  # Loss (Pa)
B11 = B9 * B10  # Hydraulic power (W)
B12 = B11 / B6  # Shaft power (W)

print('Gap (m) = ', format(B7, ".8g"), sep="")
print('Flow area (m²) = ', format(B8, ".8g"), sep="")
print('Flow (m³/s) = ', format(B9, ".8g"), sep="")
print('Loss (Pa) = ', format(B10, ".8g"), sep="")
print('Hydraulic power (W) = ', format(B11, ".8g"), sep="")
print('Shaft power (W) = ', format(B12, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B7 = B2 / 1000
    B8 = B7 * B3
    B9 = B1 * B8
    B10 = 12 * B5 * B4 * B1 / (1000 * B7 ** 2)
    B11 = B9 * B10
    B12 = B11 / B6
    return B12
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Velocity (m/s)', 'Shaft power (W)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Velocity (m/s)')
ax.set_ylabel('Shaft power (W)')
ax.set_title("SLS13 · Example 2")
ax.grid(alpha=0.2)
plt.show()
