from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.0  # Pressure (bar)
B2 = 2.0  # Dry mass (kg/m²)
B3 = 2.0  # Reference α (10¹² m/kg)
B4 = 0.5  # Exponent
B5 = 1.0  # Cloth R (10¹² m⁻¹)
B6 = 12.0  # Area (m²)
B7 = B3 * B1 ** B4  # Operating α (10¹² m/kg)
B8 = B7 * B2  # Cake R (10¹² m⁻¹)
B9 = B8 + B5  # Total R (10¹² m⁻¹)
B10 = 360 * B1 / B9  # Flux (L/(m² h))
B11 = B1 * B8 / B9  # Cake loss (bar)
B12 = B10 * B6 / 1000  # Throughput (m³/h)

print('Operating α (10¹² m/kg) = ', format(B7, ".8g"), sep="")
print('Cake R (10¹² m⁻¹) = ', format(B8, ".8g"), sep="")
print('Total R (10¹² m⁻¹) = ', format(B9, ".8g"), sep="")
print('Flux (L/(m² h)) = ', format(B10, ".8g"), sep="")
print('Cake loss (bar) = ', format(B11, ".8g"), sep="")
print('Throughput (m³/h) = ', format(B12, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B7 = B3 * B1 ** B4
    B8 = B7 * B2
    B9 = B8 + B5
    B10 = 360 * B1 / B9
    B11 = B1 * B8 / B9
    B12 = B10 * B6 / 1000
    return B12
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Pressure (bar)', 'Throughput (m³/h)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Pressure (bar)')
ax.set_ylabel('Throughput (m³/h)')
ax.set_title("SLS08 · Example 1")
ax.grid(alpha=0.2)
plt.show()
