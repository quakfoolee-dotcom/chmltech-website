from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 20  # Rate (L/min)
B2 = 200  # Pressure limit (kPa)
B3 = 2  # Area (m²)
B4 = 1  # Specific resistance (10¹¹ m/kg)
B5 = 50  # Deposition (kg/m³)
B6 = B1 / 60000  # Flow (m³/s)
B7 = B6 / B3  # Flux (m/s)
B8 = B2 / (100000 * B7)  # Allowed total (10¹¹ m⁻¹)
B9 = B8 - 1  # Allowed cake (10¹¹ m⁻¹)
B10 = 1000 * B9 * B3 / (B4 * B5)  # Switch volume (L)
B11 = B10 / B1  # Time to switch (min)

print('Flow (m³/s) = ', format(B6, ".8g"), sep="")
print('Flux (m/s) = ', format(B7, ".8g"), sep="")
print('Allowed total (10¹¹ m⁻¹) = ', format(B8, ".8g"), sep="")
print('Allowed cake (10¹¹ m⁻¹) = ', format(B9, ".8g"), sep="")
print('Switch volume (L) = ', format(B10, ".8g"), sep="")
print('Time to switch (min) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B1 / 60000
    B7 = B6 / B3
    B8 = B2 / (100000 * B7)
    B9 = B8 - 1
    B10 = 1000 * B9 * B3 / (B4 * B5)
    B11 = B10 / B1
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Rate (L/min)', 'Time to switch (min)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Rate (L/min)')
ax.set_ylabel('Time to switch (min)')
ax.set_title("SLS07 · Example 2")
ax.grid(alpha=0.2)
plt.show()
