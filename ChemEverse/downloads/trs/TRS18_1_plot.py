from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 20  # Median (K)
B2 = 0.2  # Heat log SD
B3 = 0.15  # Capacity log SD
B4 = 0.8  # Correlation
B5 = B2 ** 2 + B3 ** 2  # Marginal sum
B6 = 2 * B4 * B2 * B3  # Cross term
B7 = B5 - B6  # Log variance
B8 = sqrt(B7)  # Log SD
B9 = exp(1.644853627 * B8)  # Tail multiplier
B10 = B1 * B9  # Upper quantile (K)

print('Marginal sum = ', format(B5, ".8g"), sep="")
print('Cross term = ', format(B6, ".8g"), sep="")
print('Log variance = ', format(B7, ".8g"), sep="")
print('Log SD = ', format(B8, ".8g"), sep="")
print('Tail multiplier = ', format(B9, ".8g"), sep="")
print('Upper quantile (K) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B2 ** 2 + B3 ** 2
    B6 = 2 * B4 * B2 * B3
    B7 = B5 - B6
    B8 = sqrt(B7)
    B9 = exp(1.644853627 * B8)
    B10 = B1 * B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Median (K)', 'Upper quantile (K)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Median (K)')
ax.set_ylabel('Upper quantile (K)')
ax.set_title("TRS18 · Example 1")
ax.grid(alpha=0.2)
plt.show()
