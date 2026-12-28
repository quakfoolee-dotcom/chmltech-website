from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 240  # Elapsed time (s)
B2 = 0.15  # Volume fraction
B3 = 4  # Free speed (mm/s)
B4 = 4.65  # Exponent
B5 = 1 - B2  # Void fraction
B6 = B3 * B5 ** B4  # Speed (mm/s)
B7 = B2 * B6  # Flux (mm/s)
B8 = B1 * B6 / 1000  # Clear depth (m)
B9 = B1 * B7 / (1000 * (0.6 - B2))  # Bed rise (m)
B10 = 2 - B8 - B9  # Uniform zone (m)

print('Void fraction = ', format(B5, ".8g"), sep="")
print('Speed (mm/s) = ', format(B6, ".8g"), sep="")
print('Flux (mm/s) = ', format(B7, ".8g"), sep="")
print('Clear depth (m) = ', format(B8, ".8g"), sep="")
print('Bed rise (m) = ', format(B9, ".8g"), sep="")
print('Uniform zone (m) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = 1 - B2
    B6 = B3 * B5 ** B4
    B7 = B2 * B6
    B8 = B1 * B6 / 1000
    B9 = B1 * B7 / (1000 * (0.6 - B2))
    B10 = 2 - B8 - B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Elapsed time (s)', 'Uniform zone (m)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Elapsed time (s)')
ax.set_ylabel('Uniform zone (m)')
ax.set_title("SLS03 · Example 1")
ax.grid(alpha=0.2)
plt.show()
