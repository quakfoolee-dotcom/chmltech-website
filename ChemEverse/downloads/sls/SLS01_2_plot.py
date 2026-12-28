from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1400  # Feed (kg/h)
B2 = 15  # Feed solids (%)
B3 = 45  # Bottom solids (%)
B4 = 3  # Top solids (%)
B5 = (B2 - B4) / (B3 - B4)  # Bottom fraction
B6 = B1 * B5  # Wet bottom (kg/h)
B7 = B1 - B6  # Wet top (kg/h)
B8 = B7 * B4 / 100  # Dry top (kg/h)
B9 = B1 * B2 / 100 - B8  # Dry bottom (kg/h)
B10 = B6 - B9  # Bottom water (kg/h)

print('Bottom fraction = ', format(B5, ".8g"), sep="")
print('Wet bottom (kg/h) = ', format(B6, ".8g"), sep="")
print('Wet top (kg/h) = ', format(B7, ".8g"), sep="")
print('Dry top (kg/h) = ', format(B8, ".8g"), sep="")
print('Dry bottom (kg/h) = ', format(B9, ".8g"), sep="")
print('Bottom water (kg/h) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = (B2 - B4) / (B3 - B4)
    B6 = B1 * B5
    B7 = B1 - B6
    B8 = B7 * B4 / 100
    B9 = B1 * B2 / 100 - B8
    B10 = B6 - B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Feed (kg/h)', 'Bottom water (kg/h)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Feed (kg/h)')
ax.set_ylabel('Bottom water (kg/h)')
ax.set_title("SLS01 · Example 2")
ax.grid(alpha=0.2)
plt.show()
