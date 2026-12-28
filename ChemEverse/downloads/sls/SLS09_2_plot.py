from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 80.0  # Target (%)
B2 = 0.05  # Rate (1/s)
B3 = 100.0  # Outer radius (mm)
B4 = 40.0  # Inner radius (mm)
B5 = 0.5  # Length (m)
B6 = pi * (B3 ** 2 - B4 ** 2) / 1000000  # Area (m²)
B7 = B5 * B6  # Volume (m³)
B8 = sqrt(B3 ** 2 - B1 * (B3 ** 2 - B4 ** 2) / 100)  # Entry radius (mm)
B9 = log(B3 / B8)  # Drift number
B10 = B9 / B2  # Residence (s)
B11 = 3600 * B7 / B10  # Feed (m³/h)

print('Area (m²) = ', format(B6, ".8g"), sep="")
print('Volume (m³) = ', format(B7, ".8g"), sep="")
print('Entry radius (mm) = ', format(B8, ".8g"), sep="")
print('Drift number = ', format(B9, ".8g"), sep="")
print('Residence (s) = ', format(B10, ".8g"), sep="")
print('Feed (m³/h) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = pi * (B3 ** 2 - B4 ** 2) / 1000000
    B7 = B5 * B6
    B8 = sqrt(B3 ** 2 - B1 * (B3 ** 2 - B4 ** 2) / 100)
    B9 = log(B3 / B8)
    B10 = B9 / B2
    B11 = 3600 * B7 / B10
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Target (%)', 'Feed (m³/h)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Target (%)')
ax.set_ylabel('Feed (m³/h)')
ax.set_title("SLS09 · Example 2")
ax.grid(alpha=0.2)
plt.show()
