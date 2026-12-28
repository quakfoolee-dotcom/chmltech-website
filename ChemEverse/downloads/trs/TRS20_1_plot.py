from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 20  # Available rise (K)
B2 = 0.1  # Release rate (1/min)
B3 = 0.05  # Loss rate (1/min)
B4 = 20  # Capacity (kJ/K)
B5 = B2 / B3  # Rate ratio
B6 = log(B5) / (B2 - B3)  # Peak time (min)
B7 = exp(-B2 * B6)  # Remaining fraction
B8 = B1 * B4 * B7  # Remaining heat (kJ)
B9 = B2 * B8  # Generation (kJ/min)
B10 = B9 / (B3 * B4)  # Peak (K)

print('Rate ratio = ', format(B5, ".8g"), sep="")
print('Peak time (min) = ', format(B6, ".8g"), sep="")
print('Remaining fraction = ', format(B7, ".8g"), sep="")
print('Remaining heat (kJ) = ', format(B8, ".8g"), sep="")
print('Generation (kJ/min) = ', format(B9, ".8g"), sep="")
print('Peak (K) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B2 / B3
    B6 = log(B5) / (B2 - B3)
    B7 = exp(-B2 * B6)
    B8 = B1 * B4 * B7
    B9 = B2 * B8
    B10 = B9 / (B3 * B4)
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Available rise (K)', 'Peak (K)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Available rise (K)')
ax.set_ylabel('Peak (K)')
ax.set_title("TRS20 · Example 1")
ax.grid(alpha=0.2)
plt.show()
