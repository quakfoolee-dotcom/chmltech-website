from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5.0  # Radius (cm)
B2 = 6.0  # Source (kW/m³)
B3 = 40.0  # Film coefficient (W/(m² K))
B4 = 1.0  # Conductivity (W/(m K))
B5 = B1 / 100  # Radius (m)
B6 = 1000 * B2  # Source (W/m³)
B7 = B6 * B5 / 3  # Exterior flux (W/m²)
B8 = B7 / B3  # Film drop (K)
B9 = B7 * B5 / (2 * B4)  # Core drop (K)
B10 = B8 + B9  # Centre rise (K)

print('Radius (m) = ', format(B5, ".8g"), sep="")
print('Source (W/m³) = ', format(B6, ".8g"), sep="")
print('Exterior flux (W/m²) = ', format(B7, ".8g"), sep="")
print('Film drop (K) = ', format(B8, ".8g"), sep="")
print('Core drop (K) = ', format(B9, ".8g"), sep="")
print('Centre rise (K) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B1 / 100
    B6 = 1000 * B2
    B7 = B6 * B5 / 3
    B8 = B7 / B3
    B9 = B7 * B5 / (2 * B4)
    B10 = B8 + B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Radius (cm)', 'Centre rise (K)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Radius (cm)')
ax.set_ylabel('Centre rise (K)')
ax.set_title("TRS15 · Example 1")
ax.grid(alpha=0.2)
plt.show()
