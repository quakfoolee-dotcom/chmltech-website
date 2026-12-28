from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 100  # Pressure (kPa)
B2 = 1800  # Blank flux (L/(m² h))
B3 = 300  # Loaded flux (L/(m² h))
B4 = 10  # Thickness (mm)
B5 = B2 / 3600000  # Blank flux (m/s)
B6 = B3 / 3600000  # Loaded flux (m/s)
B7 = B1 * 1000000 / B5  # Support (m⁻¹)
B8 = B1 * 1000000 / B6  # Total (m⁻¹)
B9 = B8 - B7  # Cake (m⁻¹)
B10 = B4 * 100000000000 / B9  # Permeability (10⁻¹⁴ m²)

print('Blank flux (m/s) = ', format(B5, ".8g"), sep="")
print('Loaded flux (m/s) = ', format(B6, ".8g"), sep="")
print('Support (m⁻¹) = ', format(B7, ".8g"), sep="")
print('Total (m⁻¹) = ', format(B8, ".8g"), sep="")
print('Cake (m⁻¹) = ', format(B9, ".8g"), sep="")
print('Permeability (10⁻¹⁴ m²) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B2 / 3600000
    B6 = B3 / 3600000
    B7 = B1 * 1000000 / B5
    B8 = B1 * 1000000 / B6
    B9 = B8 - B7
    B10 = B4 * 100000000000 / B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Pressure (kPa)', 'Permeability (10⁻¹⁴ m²)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Pressure (kPa)')
ax.set_ylabel('Permeability (10⁻¹⁴ m²)')
ax.set_title("SLS06 · Example 2")
ax.grid(alpha=0.2)
plt.show()
