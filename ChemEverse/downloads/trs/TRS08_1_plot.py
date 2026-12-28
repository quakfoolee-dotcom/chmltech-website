from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5.0  # Half-window (K)
B2 = 10.0  # Ramp (K/min)
B3 = 10.0  # Mass (mg)
B4 = 60.0  # Magnitude (J/g)
B5 = 0.02  # Residue (mW)
B6 = min(1, B1 / 10)  # Capped ratio (1)
B7 = B6 * (2 - B6)  # Captured fraction (1)
B8 = 120 * B1 / B2  # Time (s)
B9 = B3 * B4 * B7  # True area captured (mJ)
B10 = B5 * B8  # Background area (mJ)
B11 = (B9 + B10) / B3  # Reported (J/g)

print('Capped ratio (1) = ', format(B6, ".8g"), sep="")
print('Captured fraction (1) = ', format(B7, ".8g"), sep="")
print('Time (s) = ', format(B8, ".8g"), sep="")
print('True area captured (mJ) = ', format(B9, ".8g"), sep="")
print('Background area (mJ) = ', format(B10, ".8g"), sep="")
print('Reported (J/g) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = min(1, B1 / 10)
    B7 = B6 * (2 - B6)
    B8 = 120 * B1 / B2
    B9 = B3 * B4 * B7
    B10 = B5 * B8
    B11 = (B9 + B10) / B3
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Half-window (K)', 'Reported (J/g)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Half-window (K)')
ax.set_ylabel('Reported (J/g)')
ax.set_title("TRS08 · Example 1")
ax.grid(alpha=0.2)
plt.show()
