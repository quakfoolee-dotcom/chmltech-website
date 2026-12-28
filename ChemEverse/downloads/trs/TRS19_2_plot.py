from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1  # Common outage (%)
B2 = 0.05  # A conditional
B3 = 0.04  # B conditional
B4 = B1 / 100  # Shared fraction
B5 = max(0, B2 + B3 - 1)  # Lower residual
B6 = min(B2, B3)  # Upper residual
B7 = 100 * (B4 + (1 - B4) * B5)  # Lower joint (%)
B8 = 100 * (B4 + (1 - B4) * B6)  # Upper joint (%)
B9 = B8 - B7  # Width (percentage points)

print('Shared fraction = ', format(B4, ".8g"), sep="")
print('Lower residual = ', format(B5, ".8g"), sep="")
print('Upper residual = ', format(B6, ".8g"), sep="")
print('Lower joint (%) = ', format(B7, ".8g"), sep="")
print('Upper joint (%) = ', format(B8, ".8g"), sep="")
print('Width (percentage points) = ', format(B9, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B4 = B1 / 100
    B5 = max(0, B2 + B3 - 1)
    B6 = min(B2, B3)
    B7 = 100 * (B4 + (1 - B4) * B5)
    B8 = 100 * (B4 + (1 - B4) * B6)
    B9 = B8 - B7
    return B9
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Common outage (%)', 'Width (percentage points)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Common outage (%)')
ax.set_ylabel('Width (percentage points)')
ax.set_title("TRS19 · Example 2")
ax.grid(alpha=0.2)
plt.show()
