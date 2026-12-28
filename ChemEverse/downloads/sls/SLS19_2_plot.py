from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 25.0  # Circulation ratio (1)
B2 = 20.0  # Wash flow (m³/h)
B3 = 3.0  # Pressure (bar)
B4 = 0.75  # Efficiency (1)
B5 = 0.12  # Tariff (USD/kWh)
B6 = B1 * B2  # Recycle (m³/h)
B7 = B6 * 0.4 / 36  # Loop hydraulic power (kW)
B8 = B2 * B3 / 36  # Net hydraulic power (kW)
B9 = (B7 + B8) / B4  # Electrical demand (kW)
B10 = B9 * 6000  # Energy (kWh/y)
B11 = B10 * B5  # Electricity cost (USD/y)

print('Recycle (m³/h) = ', format(B6, ".8g"), sep="")
print('Loop hydraulic power (kW) = ', format(B7, ".8g"), sep="")
print('Net hydraulic power (kW) = ', format(B8, ".8g"), sep="")
print('Electrical demand (kW) = ', format(B9, ".8g"), sep="")
print('Energy (kWh/y) = ', format(B10, ".8g"), sep="")
print('Electricity cost (USD/y) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B1 * B2
    B7 = B6 * 0.4 / 36
    B8 = B2 * B3 / 36
    B9 = (B7 + B8) / B4
    B10 = B9 * 6000
    B11 = B10 * B5
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Circulation ratio (1)', 'Electricity cost (USD/y)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Circulation ratio (1)')
ax.set_ylabel('Electricity cost (USD/y)')
ax.set_title("SLS19 · Example 2")
ax.grid(alpha=0.2)
plt.show()
