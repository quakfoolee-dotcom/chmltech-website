from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 40.0  # Frequency (Hz)
B2 = 2.0  # Full stroke (mm)
B3 = 1.0  # Viscosity (mm²/s)
B4 = 2 * pi * B1  # Angular speed (rad/s)
B5 = B2 / 2000  # Amplitude (m)
B6 = B4 * B5  # Peak speed (m/s)
B7 = sqrt(2 * B3 / 1000000 / B4)  # Depth (m)
B8 = sqrt(2) * B6 / B7  # Peak shear (1/s)
B9 = 1000 * B3 / 1000000 * B8  # Peak stress (Pa)

print('Angular speed (rad/s) = ', format(B4, ".8g"), sep="")
print('Amplitude (m) = ', format(B5, ".8g"), sep="")
print('Peak speed (m/s) = ', format(B6, ".8g"), sep="")
print('Depth (m) = ', format(B7, ".8g"), sep="")
print('Peak shear (1/s) = ', format(B8, ".8g"), sep="")
print('Peak stress (Pa) = ', format(B9, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B4 = 2 * pi * B1
    B5 = B2 / 2000
    B6 = B4 * B5
    B7 = sqrt(2 * B3 / 1000000 / B4)
    B8 = sqrt(2) * B6 / B7
    B9 = 1000 * B3 / 1000000 * B8
    return B9
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Frequency (Hz)', 'Peak stress (Pa)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Frequency (Hz)')
ax.set_ylabel('Peak stress (Pa)')
ax.set_title("SLS15 · Example 1")
ax.grid(alpha=0.2)
plt.show()
