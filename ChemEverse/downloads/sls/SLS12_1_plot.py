from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 30.0  # Flux (L/(m² h))
B2 = 5.0  # Diffusivity (10⁻¹⁰ m²/s)
B3 = 60.0  # Thickness (μm)
B4 = 5.0  # Bulk (g/L)
B5 = 40.0  # Threshold (g/L)
B6 = 360 * B2 / B3  # Transfer (L/(m² h))
B7 = B1 / B6  # Exposure ratio
B8 = B4 * exp(B7 / 2)  # Midpoint (g/L)
B9 = B4 * exp(B7)  # Wall (g/L)
B10 = B6 * log(B5 / B4)  # Limit (L/(m² h))
B11 = B10 - B1  # Margin (L/(m² h))

print('Transfer (L/(m² h)) = ', format(B6, ".8g"), sep="")
print('Exposure ratio = ', format(B7, ".8g"), sep="")
print('Midpoint (g/L) = ', format(B8, ".8g"), sep="")
print('Wall (g/L) = ', format(B9, ".8g"), sep="")
print('Limit (L/(m² h)) = ', format(B10, ".8g"), sep="")
print('Margin (L/(m² h)) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = 360 * B2 / B3
    B7 = B1 / B6
    B8 = B4 * exp(B7 / 2)
    B9 = B4 * exp(B7)
    B10 = B6 * log(B5 / B4)
    B11 = B10 - B1
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Flux (L/(m² h))', 'Margin (L/(m² h))']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Flux (L/(m² h))')
ax.set_ylabel('Margin (L/(m² h))')
ax.set_title("SLS12 · Example 1")
ax.grid(alpha=0.2)
plt.show()
