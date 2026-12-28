from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 30.0  # Interval (s)
B2 = 2.0  # First rise (K)
B3 = 3.0  # Second rise (K)
B4 = 60.0  # Power (W)
B5 = B3 / B2  # Rise ratio (1)
B6 = B5 - 1  # Gap fraction (1)
B7 = -B1 / log(B6)  # Response time (s)
B8 = B2 / (1 - B6)  # Final rise (K)
B9 = B4 / B8  # Conductance (W/K)
B10 = B9 * B7  # Capacity (J/K)

print('Rise ratio (1) = ', format(B5, ".8g"), sep="")
print('Gap fraction (1) = ', format(B6, ".8g"), sep="")
print('Response time (s) = ', format(B7, ".8g"), sep="")
print('Final rise (K) = ', format(B8, ".8g"), sep="")
print('Conductance (W/K) = ', format(B9, ".8g"), sep="")
print('Capacity (J/K) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B3 / B2
    B6 = B5 - 1
    B7 = -B1 / log(B6)
    B8 = B2 / (1 - B6)
    B9 = B4 / B8
    B10 = B9 * B7
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Interval (s)', 'Capacity (J/K)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Interval (s)')
ax.set_ylabel('Capacity (J/K)')
ax.set_title("TRS07 · Example 2")
ax.grid(alpha=0.2)
plt.show()
