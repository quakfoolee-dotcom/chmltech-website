from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 12  # Reference (K)
B2 = 3.2  # Coarse excess (%)
B3 = 0.8  # Fine excess (%)
B4 = B1 * B2 / 100  # Coarse error (K)
B5 = B1 * B3 / 100  # Fine error (K)
B6 = B1 + B4  # Coarse rise (K)
B7 = B1 + B5  # Fine rise (K)
B8 = (B6 - B7) / 3  # Correction (K)
B9 = B7 - B8  # Extrapolation (K)

print('Coarse error (K) = ', format(B4, ".8g"), sep="")
print('Fine error (K) = ', format(B5, ".8g"), sep="")
print('Coarse rise (K) = ', format(B6, ".8g"), sep="")
print('Fine rise (K) = ', format(B7, ".8g"), sep="")
print('Correction (K) = ', format(B8, ".8g"), sep="")
print('Extrapolation (K) = ', format(B9, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B4 = B1 * B2 / 100
    B5 = B1 * B3 / 100
    B6 = B1 + B4
    B7 = B1 + B5
    B8 = (B6 - B7) / 3
    B9 = B7 - B8
    return B9
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Reference (K)', 'Extrapolation (K)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Reference (K)')
ax.set_ylabel('Extrapolation (K)')
ax.set_title("TRS17 · Example 2")
ax.grid(alpha=0.2)
plt.show()
