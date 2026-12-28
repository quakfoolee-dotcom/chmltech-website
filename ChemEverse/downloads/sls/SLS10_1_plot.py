from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 200.0  # Wash volume (L)
B2 = 100.0  # Holdup (L)
B3 = 0.2  # Slow fraction
B4 = 0.2  # Slow turnover
B5 = 10.0  # Chloride (g/L)
B6 = B1 / B2  # Wash ratio
B7 = (1 - B3 * B4) / (1 - B3)  # Fast turnover
B8 = exp(-B7 * B6)  # Fast ratio
B9 = exp(-B4 * B6)  # Slow ratio
B10 = (1 - B3) * B8 + B3 * B9  # Residual fraction
B11 = B10 * B5 * B2  # Residual mass (g)

print('Wash ratio = ', format(B6, ".8g"), sep="")
print('Fast turnover = ', format(B7, ".8g"), sep="")
print('Fast ratio = ', format(B8, ".8g"), sep="")
print('Slow ratio = ', format(B9, ".8g"), sep="")
print('Residual fraction = ', format(B10, ".8g"), sep="")
print('Residual mass (g) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B1 / B2
    B7 = (1 - B3 * B4) / (1 - B3)
    B8 = exp(-B7 * B6)
    B9 = exp(-B4 * B6)
    B10 = (1 - B3) * B8 + B3 * B9
    B11 = B10 * B5 * B2
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Wash volume (L)', 'Residual mass (g)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Wash volume (L)')
ax.set_ylabel('Residual mass (g)')
ax.set_title("SLS10 · Example 1")
ax.grid(alpha=0.2)
plt.show()
