from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.0  # Net pressure (bar)
B2 = 60.0  # Permeance (L/(m² h bar))
B3 = 0.0005  # Deposition (m² h/(L min))
B4 = 0.02  # Removal (min⁻¹)
B5 = 25.0  # Area (m²)
B6 = B1 * B2  # Clean flux (L/(m² h))
B7 = B3 * B6  # Initial slope (1/min)
B8 = B7 / B4  # Rate ratio
B9 = (sqrt(1 + 4 * B8) - 1) / 2  # Steady resistance ratio
B10 = B6 / (1 + B9)  # Steady flux (L/(m² h))
B11 = B10 * B5 / 1000  # Production (m³/h)

print('Clean flux (L/(m² h)) = ', format(B6, ".8g"), sep="")
print('Initial slope (1/min) = ', format(B7, ".8g"), sep="")
print('Rate ratio = ', format(B8, ".8g"), sep="")
print('Steady resistance ratio = ', format(B9, ".8g"), sep="")
print('Steady flux (L/(m² h)) = ', format(B10, ".8g"), sep="")
print('Production (m³/h) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B1 * B2
    B7 = B3 * B6
    B8 = B7 / B4
    B9 = (sqrt(1 + 4 * B8) - 1) / 2
    B10 = B6 / (1 + B9)
    B11 = B10 * B5 / 1000
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Net pressure (bar)', 'Production (m³/h)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Net pressure (bar)')
ax.set_ylabel('Production (m³/h)')
ax.set_title("SLS14 · Example 1")
ax.grid(alpha=0.2)
plt.show()
