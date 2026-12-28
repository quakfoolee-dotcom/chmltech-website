from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.45  # Speed A (mm/s)
B2 = 1.42  # Speed B (mm/s)
B3 = 0.1  # Fraction A
B4 = 0.2  # Fraction B
B5 = B1 / B2  # Speed ratio
B6 = (1 - B3) / (1 - B4)  # Void ratio
B7 = log(B5) / log(B6)  # Exponent
B8 = B1 / (1 - B3) ** B7  # Free speed (mm/s)
B9 = 1 / (1 + B7)  # Peak fraction
B10 = B9 * B8 * (1 - B9) ** B7  # Peak flux (mm/s)

print('Speed ratio = ', format(B5, ".8g"), sep="")
print('Void ratio = ', format(B6, ".8g"), sep="")
print('Exponent = ', format(B7, ".8g"), sep="")
print('Free speed (mm/s) = ', format(B8, ".8g"), sep="")
print('Peak fraction = ', format(B9, ".8g"), sep="")
print('Peak flux (mm/s) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B1 / B2
    B6 = (1 - B3) / (1 - B4)
    B7 = log(B5) / log(B6)
    B8 = B1 / (1 - B3) ** B7
    B9 = 1 / (1 + B7)
    B10 = B9 * B8 * (1 - B9) ** B7
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Speed A (mm/s)', 'Peak flux (mm/s)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Speed A (mm/s)')
ax.set_ylabel('Peak flux (mm/s)')
ax.set_title("SLS03 · Example 2")
ax.grid(alpha=0.2)
plt.show()
