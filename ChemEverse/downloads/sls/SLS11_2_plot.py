from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.25  # Permeate limit (g/L)
B2 = 5.0  # Feed (g/L)
B3 = 2.0  # Salt B (L/(m² h))
B4 = 3.0  # Water A (L/(m² h bar))
B5 = 3.0  # Osmotic pressure (bar)
B6 = 20.0  # Area (m²)
B7 = B1 / B2  # Passage
B8 = 1 - B7  # Rejection
B9 = B3 * B8 / B7  # Flux (L/(m² h))
B10 = B9 / B4 + B5 * B8  # Pressure (bar)
B11 = B9 * B6  # Permeate (L/h)
B12 = B11 * B1  # Salt load (g/h)

print('Passage = ', format(B7, ".8g"), sep="")
print('Rejection = ', format(B8, ".8g"), sep="")
print('Flux (L/(m² h)) = ', format(B9, ".8g"), sep="")
print('Pressure (bar) = ', format(B10, ".8g"), sep="")
print('Permeate (L/h) = ', format(B11, ".8g"), sep="")
print('Salt load (g/h) = ', format(B12, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B7 = B1 / B2
    B8 = 1 - B7
    B9 = B3 * B8 / B7
    B10 = B9 / B4 + B5 * B8
    B11 = B9 * B6
    B12 = B11 * B1
    return B12
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Permeate limit (g/L)', 'Salt load (g/h)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Permeate limit (g/L)')
ax.set_ylabel('Salt load (g/h)')
ax.set_title("SLS11 · Example 2")
ax.grid(alpha=0.2)
plt.show()
