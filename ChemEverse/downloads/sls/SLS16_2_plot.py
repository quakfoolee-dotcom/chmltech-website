from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.0  # Dose (DV)
B2 = 4.0  # Cycles (1)
B3 = 0.72  # Clearance (1/DV)
B4 = 300.0  # Volume (L)
B5 = B1 * B4 / B2  # Water per cycle (L)
B6 = B4 + B5  # Peak volume (L)
B7 = (B4 / B6) ** B3  # Cycle ratio (1)
B8 = 100 * B7 ** B2  # Cyclic residue (%)
B9 = 100 * exp(-B1 * B3)  # Continuous residue (%)
B10 = B8 - B9  # Gap (points)

print('Water per cycle (L) = ', format(B5, ".8g"), sep="")
print('Peak volume (L) = ', format(B6, ".8g"), sep="")
print('Cycle ratio (1) = ', format(B7, ".8g"), sep="")
print('Cyclic residue (%) = ', format(B8, ".8g"), sep="")
print('Continuous residue (%) = ', format(B9, ".8g"), sep="")
print('Gap (points) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B1 * B4 / B2
    B6 = B4 + B5
    B7 = (B4 / B6) ** B3
    B8 = 100 * B7 ** B2
    B9 = 100 * exp(-B1 * B3)
    B10 = B8 - B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Dose (DV)', 'Gap (points)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Dose (DV)')
ax.set_ylabel('Gap (points)')
ax.set_title("SLS16 · Example 2")
ax.grid(alpha=0.2)
plt.show()
