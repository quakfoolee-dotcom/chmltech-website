from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 60  # Dry load (kg/m²)
B2 = 150  # Strength (Pa)
B3 = 0.1  # Gel fraction
B4 = 4  # Exponent
B5 = 9.81 * B1  # Dry weight (Pa)
B6 = B5 * 1000 / 2650  # Buoyancy (Pa)
B7 = B5 - B6  # Base stress (Pa)
B8 = B7 / B2  # Stress ratio
B9 = (1 + B8) ** (1 / B4)  # Concentration factor
B10 = B3 * B9  # Base fraction

print('Dry weight (Pa) = ', format(B5, ".8g"), sep="")
print('Buoyancy (Pa) = ', format(B6, ".8g"), sep="")
print('Base stress (Pa) = ', format(B7, ".8g"), sep="")
print('Stress ratio = ', format(B8, ".8g"), sep="")
print('Concentration factor = ', format(B9, ".8g"), sep="")
print('Base fraction = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = 9.81 * B1
    B6 = B5 * 1000 / 2650
    B7 = B5 - B6
    B8 = B7 / B2
    B9 = (1 + B8) ** (1 / B4)
    B10 = B3 * B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Dry load (kg/m²)', 'Base fraction']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Dry load (kg/m²)')
ax.set_ylabel('Base fraction')
ax.set_title("SLS05 · Example 1")
ax.grid(alpha=0.2)
plt.show()
