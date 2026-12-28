from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.5  # Distance (m)
B2 = 20  # Time (s)
B3 = 200  # Diameter (µm)
B4 = 1650  # Contrast (kg/m³)
B5 = B1 / B2  # Speed (m/s)
B6 = B3 / 1000000  # Diameter (m)
B7 = 1000 * B5 * B6 / 0.001  # Reynolds number
B8 = 4 * B4 * 9.81 * B6 / (3 * 1000 * B5 ** 2)  # Observed coefficient
B9 = 24 / B7 * (1 + 0.15 * B7 ** 0.687)  # Expected coefficient
B10 = 100 * (B8 / B9 - 1)  # Signed difference (%)

print('Speed (m/s) = ', format(B5, ".8g"), sep="")
print('Diameter (m) = ', format(B6, ".8g"), sep="")
print('Reynolds number = ', format(B7, ".8g"), sep="")
print('Observed coefficient = ', format(B8, ".8g"), sep="")
print('Expected coefficient = ', format(B9, ".8g"), sep="")
print('Signed difference (%) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B1 / B2
    B6 = B3 / 1000000
    B7 = 1000 * B5 * B6 / 0.001
    B8 = 4 * B4 * 9.81 * B6 / (3 * 1000 * B5 ** 2)
    B9 = 24 / B7 * (1 + 0.15 * B7 ** 0.687)
    B10 = 100 * (B8 / B9 - 1)
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Distance (m)', 'Signed difference (%)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Distance (m)')
ax.set_ylabel('Signed difference (%)')
ax.set_title("SLS02 · Example 2")
ax.grid(alpha=0.2)
plt.show()
