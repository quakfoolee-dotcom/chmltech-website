from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.01  # Shared probability
B2 = 0.05  # A conditional
B3 = 0.04  # B conditional
B4 = 0.5  # Demand rate (1/y)
B5 = 0.5  # Conditional effect
B6 = 1 - B1  # Support present
B7 = B2 * B3  # Conditional joint
B8 = B6 * B7  # Residual branch
B9 = B1 + B8  # Joint probability
B10 = 100 * B1 / B9  # Shared share (%)
B11 = B9 * B4 * B5  # Effect rate (1/y)

print('Support present = ', format(B6, ".8g"), sep="")
print('Conditional joint = ', format(B7, ".8g"), sep="")
print('Residual branch = ', format(B8, ".8g"), sep="")
print('Joint probability = ', format(B9, ".8g"), sep="")
print('Shared share (%) = ', format(B10, ".8g"), sep="")
print('Effect rate (1/y) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = 1 - B1
    B7 = B2 * B3
    B8 = B6 * B7
    B9 = B1 + B8
    B10 = 100 * B1 / B9
    B11 = B9 * B4 * B5
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Shared probability', 'Effect rate (1/y)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Shared probability')
ax.set_ylabel('Effect rate (1/y)')
ax.set_title("TRS19 · Example 1")
ax.grid(alpha=0.2)
plt.show()
