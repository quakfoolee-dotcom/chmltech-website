from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1.0  # Velocity (m/s)
B2 = 1.0  # Radius (μm)
B3 = 0.5  # Gap (mm)
B4 = 0.2  # Background D (μm²/s)
B5 = 0.08  # Bulk fraction
B6 = 6000 * B1 / B3  # Shear rate (s⁻¹)
B7 = 0.003 * B2 ** 2 * B6  # Migration D (μm²/s)
B8 = B4 + B7  # Total D (μm²/s)
B9 = 3.6 * (2 * B8 ** 2 * B6 / 1000000) ** (1 / 3)  # Transfer (L/(m² h))
B10 = log(0.45 / B5)  # Log concentration ratio
B11 = B9 * B10  # Threshold flux (L/(m² h))

print('Shear rate (s⁻¹) = ', format(B6, ".8g"), sep="")
print('Migration D (μm²/s) = ', format(B7, ".8g"), sep="")
print('Total D (μm²/s) = ', format(B8, ".8g"), sep="")
print('Transfer (L/(m² h)) = ', format(B9, ".8g"), sep="")
print('Log concentration ratio = ', format(B10, ".8g"), sep="")
print('Threshold flux (L/(m² h)) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = 6000 * B1 / B3
    B7 = 0.003 * B2 ** 2 * B6
    B8 = B4 + B7
    B9 = 3.6 * (2 * B8 ** 2 * B6 / 1000000) ** (1 / 3)
    B10 = log(0.45 / B5)
    B11 = B9 * B10
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Velocity (m/s)', 'Threshold flux (L/(m² h))']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Velocity (m/s)')
ax.set_ylabel('Threshold flux (L/(m² h))')
ax.set_title("SLS13 · Example 1")
ax.grid(alpha=0.2)
plt.show()
