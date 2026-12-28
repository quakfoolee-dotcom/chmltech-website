from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1000  # Feed (kg/h)
B2 = 15  # Feed solids (%)
B3 = 90  # Capture (%)
B4 = 20  # Water split (%)
B5 = B1 * B2 / 100  # Dry feed (kg/h)
B6 = B1 - B5  # Water feed (kg/h)
B7 = B5 * B3 / 100  # Dry bottom (kg/h)
B8 = B7 + B6 * B4 / 100  # Wet bottom (kg/h)
B9 = B5 - B7  # Dry loss (kg/h)
B10 = 100 * B9 / (B1 - B8)  # Top solids (%)

print('Dry feed (kg/h) = ', format(B5, ".8g"), sep="")
print('Water feed (kg/h) = ', format(B6, ".8g"), sep="")
print('Dry bottom (kg/h) = ', format(B7, ".8g"), sep="")
print('Wet bottom (kg/h) = ', format(B8, ".8g"), sep="")
print('Dry loss (kg/h) = ', format(B9, ".8g"), sep="")
print('Top solids (%) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B1 * B2 / 100
    B6 = B1 - B5
    B7 = B5 * B3 / 100
    B8 = B7 + B6 * B4 / 100
    B9 = B5 - B7
    B10 = 100 * B9 / (B1 - B8)
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Feed (kg/h)', 'Top solids (%)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Feed (kg/h)')
ax.set_ylabel('Top solids (%)')
ax.set_title("SLS01 · Example 1")
ax.grid(alpha=0.2)
plt.show()
