from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 500.0  # Volume (L)
B2 = 0.9  # Sieving (1)
B3 = 0.8  # Efficiency (1)
B4 = 400.0  # Permeate (L/h)
B5 = B2 * B3  # Clearance (1/DV)
B6 = 800 / 8  # Reduction ratio (1)
B7 = log(B6) / B5  # Dose (DV)
B8 = B7 * B1  # Supply (L)
B9 = B8 / B4  # Duration (h)
B10 = B8 - 3000  # Water above 3 m³ (L)

print('Clearance (1/DV) = ', format(B5, ".8g"), sep="")
print('Reduction ratio (1) = ', format(B6, ".8g"), sep="")
print('Dose (DV) = ', format(B7, ".8g"), sep="")
print('Supply (L) = ', format(B8, ".8g"), sep="")
print('Duration (h) = ', format(B9, ".8g"), sep="")
print('Water above 3 m³ (L) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B2 * B3
    B6 = 800 / 8
    B7 = log(B6) / B5
    B8 = B7 * B1
    B9 = B8 / B4
    B10 = B8 - 3000
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Volume (L)', 'Water above 3 m³ (L)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Volume (L)')
ax.set_ylabel('Water above 3 m³ (L)')
ax.set_title("SLS16 · Example 1")
ax.grid(alpha=0.2)
plt.show()
