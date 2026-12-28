from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.2  # Displacement (1)
B2 = 0.2  # Span (1)
B3 = 0.1  # Log SD (1)
B4 = 1.96  # Multiplier (1)
B5 = B1 / B2  # Scaled distance (1)
B6 = B3 ** 2 * (0.5 + 2 * B5 ** 2)  # Mean variance (1)
B7 = sqrt(B6)  # Mean log SE (1)
B8 = exp(B4 * B7)  # Median factor (1)
B9 = sqrt(B6 + B3 ** 2)  # Future log SD (1)
B10 = exp(B4 * B9)  # Prediction factor (1)

print('Scaled distance (1) = ', format(B5, ".8g"), sep="")
print('Mean variance (1) = ', format(B6, ".8g"), sep="")
print('Mean log SE (1) = ', format(B7, ".8g"), sep="")
print('Median factor (1) = ', format(B8, ".8g"), sep="")
print('Future log SD (1) = ', format(B9, ".8g"), sep="")
print('Prediction factor (1) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B1 / B2
    B6 = B3 ** 2 * (0.5 + 2 * B5 ** 2)
    B7 = sqrt(B6)
    B8 = exp(B4 * B7)
    B9 = sqrt(B6 + B3 ** 2)
    B10 = exp(B4 * B9)
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Displacement (1)', 'Prediction factor (1)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Displacement (1)')
ax.set_ylabel('Prediction factor (1)')
ax.set_title("TRS10 · Example 2")
ax.grid(alpha=0.2)
plt.show()
