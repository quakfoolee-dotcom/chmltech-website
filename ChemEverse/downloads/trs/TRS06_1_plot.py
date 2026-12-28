from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 60.0  # Duration (s)
B2 = 60.0  # Power (W)
B3 = 600.0  # Capacity (J/K)
B4 = 10.0  # Conductance (W/K)
B5 = B3 / B4  # Time constant (s)
B6 = 1 - exp(-B1 / B5)  # Transmitted fraction (1)
B7 = B2 * B6 / B4  # Rise (K)
B8 = B3 * B7  # Stored (J)
B9 = B2 * B1  # Input (J)
B10 = B9 - B8  # Removed (J)

print('Time constant (s) = ', format(B5, ".8g"), sep="")
print('Transmitted fraction (1) = ', format(B6, ".8g"), sep="")
print('Rise (K) = ', format(B7, ".8g"), sep="")
print('Stored (J) = ', format(B8, ".8g"), sep="")
print('Input (J) = ', format(B9, ".8g"), sep="")
print('Removed (J) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B3 / B4
    B6 = 1 - exp(-B1 / B5)
    B7 = B2 * B6 / B4
    B8 = B3 * B7
    B9 = B2 * B1
    B10 = B9 - B8
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Duration (s)', 'Removed (J)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Duration (s)')
ax.set_ylabel('Removed (J)')
ax.set_title("TRS06 · Example 1")
ax.grid(alpha=0.2)
plt.show()
