from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.3  # Release (1/DV)
B2 = 0.6  # Uptake (1/DV)
B3 = 0.9  # Clearance (1/DV)
B4 = B1 + B2 + B3  # Rate sum (1/DV)
B5 = B1 * B3  # Rate product (1/DV²)
B6 = sqrt(B4 ** 2 - 4 * B5)  # Root spacing (1/DV)
B7 = (B4 + B6) / 2  # Fast rate (1/DV)
B8 = B5 / B7  # Slow rate (1/DV)
B9 = log(2) / B8  # Tail half-dose (DV)

print('Rate sum (1/DV) = ', format(B4, ".8g"), sep="")
print('Rate product (1/DV²) = ', format(B5, ".8g"), sep="")
print('Root spacing (1/DV) = ', format(B6, ".8g"), sep="")
print('Fast rate (1/DV) = ', format(B7, ".8g"), sep="")
print('Slow rate (1/DV) = ', format(B8, ".8g"), sep="")
print('Tail half-dose (DV) = ', format(B9, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B4 = B1 + B2 + B3
    B5 = B1 * B3
    B6 = sqrt(B4 ** 2 - 4 * B5)
    B7 = (B4 + B6) / 2
    B8 = B5 / B7
    B9 = log(2) / B8
    return B9
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Release (1/DV)', 'Tail half-dose (DV)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Release (1/DV)')
ax.set_ylabel('Tail half-dose (DV)')
ax.set_title("SLS17 · Example 1")
ax.grid(alpha=0.2)
plt.show()
