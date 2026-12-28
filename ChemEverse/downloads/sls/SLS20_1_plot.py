from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 200.0  # Feed (mg/L)
B2 = 40.0  # Area (m²)
B3 = 30.0  # Initial flux (L/(m² h))
B4 = 0.25  # Decay (1/h)
B5 = 0.72  # Clearance (1/DV)
B6 = B1 * 2 ** 0.2  # Wash start (mg/L)
B7 = log(B6 / 30) / B5  # Dose (DV)
B8 = 1000 * B7  # Water (L)
B9 = B4 * B8 / (B2 * B3)  # Dimensionless time term (1)
B10 = (exp(B9) - 1) / B4  # Wash time (h)
B11 = B10 + 1.5  # Cycle time (h)

print('Wash start (mg/L) = ', format(B6, ".8g"), sep="")
print('Dose (DV) = ', format(B7, ".8g"), sep="")
print('Water (L) = ', format(B8, ".8g"), sep="")
print('Dimensionless time term (1) = ', format(B9, ".8g"), sep="")
print('Wash time (h) = ', format(B10, ".8g"), sep="")
print('Cycle time (h) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B1 * 2 ** 0.2
    B7 = log(B6 / 30) / B5
    B8 = 1000 * B7
    B9 = B4 * B8 / (B2 * B3)
    B10 = (exp(B9) - 1) / B4
    B11 = B10 + 1.5
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Feed (mg/L)', 'Cycle time (h)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Feed (mg/L)')
ax.set_ylabel('Cycle time (h)')
ax.set_title("SLS20 · Example 1")
ax.grid(alpha=0.2)
plt.show()
