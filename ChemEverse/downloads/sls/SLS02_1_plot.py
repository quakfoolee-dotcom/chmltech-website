from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 20  # Diameter (µm)
B2 = 1  # Viscosity (mPa s)
B3 = 1650  # Contrast (kg/m³)
B4 = 1  # Fall (m)
B5 = B1 / 1000000  # Diameter (m)
B6 = B2 / 1000  # Viscosity (Pa s)
B7 = B3 * 9.81 * B5 ** 2 / (18 * B6)  # Stokes speed (m/s)
B8 = 1000 * B7 * B5 / B6  # Trial Reynolds number
B9 = 1 + 0.15 * B8 ** 0.687  # Trial drag factor
B10 = B4 / B7  # Stokes time (s)

print('Diameter (m) = ', format(B5, ".8g"), sep="")
print('Viscosity (Pa s) = ', format(B6, ".8g"), sep="")
print('Stokes speed (m/s) = ', format(B7, ".8g"), sep="")
print('Trial Reynolds number = ', format(B8, ".8g"), sep="")
print('Trial drag factor = ', format(B9, ".8g"), sep="")
print('Stokes time (s) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B1 / 1000000
    B6 = B2 / 1000
    B7 = B3 * 9.81 * B5 ** 2 / (18 * B6)
    B8 = 1000 * B7 * B5 / B6
    B9 = 1 + 0.15 * B8 ** 0.687
    B10 = B4 / B7
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Diameter (µm)', 'Stokes time (s)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Diameter (µm)')
ax.set_ylabel('Stokes time (s)')
ax.set_title("SLS02 · Example 1")
ax.grid(alpha=0.2)
plt.show()
