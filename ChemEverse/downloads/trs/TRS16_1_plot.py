from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4  # Time scale (min)
B2 = 1  # Feedback
B3 = 1  # Cubic coefficient
B4 = 1  # Coordinate
B5 = B2 * B4  # Linear share
B6 = B3 * B4 ** 3  # Cubic share
B7 = B6 - B5  # Required bias
B8 = (B2 - 3 * B3 * B4 ** 2) / B1  # Exponent (1/min)
B9 = exp(B8)  # One-minute gain
B10 = log(0.1) / B8  # Time to one tenth (min)

print('Linear share = ', format(B5, ".8g"), sep="")
print('Cubic share = ', format(B6, ".8g"), sep="")
print('Required bias = ', format(B7, ".8g"), sep="")
print('Exponent (1/min) = ', format(B8, ".8g"), sep="")
print('One-minute gain = ', format(B9, ".8g"), sep="")
print('Time to one tenth (min) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B2 * B4
    B6 = B3 * B4 ** 3
    B7 = B6 - B5
    B8 = (B2 - 3 * B3 * B4 ** 2) / B1
    B9 = exp(B8)
    B10 = log(0.1) / B8
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Time scale (min)', 'Time to one tenth (min)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Time scale (min)')
ax.set_ylabel('Time to one tenth (min)')
ax.set_title("TRS16 · Example 1")
ax.grid(alpha=0.2)
plt.show()
