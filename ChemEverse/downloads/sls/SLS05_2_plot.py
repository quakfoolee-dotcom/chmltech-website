from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 100  # Dry load (kg/m²)
B2 = 150  # Strength (Pa)
B3 = 4  # Exponent
B4 = 0.1  # Gel fraction
B5 = B1 * 9.81 * 1650 / 2650  # Stress (Pa)
B6 = 1 - 1 / B3  # Integral exponent
B7 = ((1 + B5 / B2) ** B6 - 1) / B6  # Dimensionless height
B8 = B7 * B2 / (1650 * 9.81 * B4)  # Height (m)
B9 = B1 / 2650  # Solid depth (m)
B10 = B9 / B8  # Mean fraction

print('Stress (Pa) = ', format(B5, ".8g"), sep="")
print('Integral exponent = ', format(B6, ".8g"), sep="")
print('Dimensionless height = ', format(B7, ".8g"), sep="")
print('Height (m) = ', format(B8, ".8g"), sep="")
print('Solid depth (m) = ', format(B9, ".8g"), sep="")
print('Mean fraction = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B1 * 9.81 * 1650 / 2650
    B6 = 1 - 1 / B3
    B7 = ((1 + B5 / B2) ** B6 - 1) / B6
    B8 = B7 * B2 / (1650 * 9.81 * B4)
    B9 = B1 / 2650
    B10 = B9 / B8
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Dry load (kg/m²)', 'Mean fraction']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Dry load (kg/m²)')
ax.set_ylabel('Mean fraction')
ax.set_title("SLS05 · Example 2")
ax.grid(alpha=0.2)
plt.show()
