from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.0  # Film drop (K)
B2 = 0.08  # Radius (m)
B3 = 9.0  # Source (kW/m³)
B4 = 6.0  # Interior drop (K)
B5 = B3 * 1000  # Source (W/m³)
B6 = B5 * B2 / 3  # Surface flux (W/m²)
B7 = B6 / B1  # Film coefficient (W/(m² K))
B8 = B4 / B2  # Mean radial gradient magnitude (K/m)
B9 = B6 / (2 * B8)  # Conductivity (W/(m K))
B10 = B7 * B2 / B9  # Biot number (1)

print('Source (W/m³) = ', format(B5, ".8g"), sep="")
print('Surface flux (W/m²) = ', format(B6, ".8g"), sep="")
print('Film coefficient (W/(m² K)) = ', format(B7, ".8g"), sep="")
print('Mean radial gradient magnitude (K/m) = ', format(B8, ".8g"), sep="")
print('Conductivity (W/(m K)) = ', format(B9, ".8g"), sep="")
print('Biot number (1) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B3 * 1000
    B6 = B5 * B2 / 3
    B7 = B6 / B1
    B8 = B4 / B2
    B9 = B6 / (2 * B8)
    B10 = B7 * B2 / B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Film drop (K)', 'Biot number (1)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Film drop (K)')
ax.set_ylabel('Biot number (1)')
ax.set_title("TRS15 · Example 2")
ax.grid(alpha=0.2)
plt.show()
