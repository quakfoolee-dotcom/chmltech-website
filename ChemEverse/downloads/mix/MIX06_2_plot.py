from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 380.0  # Liquid power (W)
B2 = 15.5  # Local multiplier (–)
B3 = 0.46  # Liquid volume (m³)
B4 = 1.75  # Kinematic viscosity (mm²/s)
B5 = B1 / (1000 * B3)  # Mean dissipation (W/kg)
B6 = B2 * B5  # Local dissipation (W/kg)
B7 = B4 / 1000000  # SI viscosity (m²/s)
B8 = 1000 * sqrt(B7 / B6)  # Kolmogorov time (ms)
B9 = (B7 * B6) ** 0.25  # Velocity scale (m/s)
B10 = 1000000 * (B7 ** 3 / B6) ** 0.25  # Kolmogorov length (µm)

print('Mean dissipation (W/kg) = ', format(B5, ".8g"), sep="")
print('Local dissipation (W/kg) = ', format(B6, ".8g"), sep="")
print('SI viscosity (m²/s) = ', format(B7, ".8g"), sep="")
print('Kolmogorov time (ms) = ', format(B8, ".8g"), sep="")
print('Velocity scale (m/s) = ', format(B9, ".8g"), sep="")
print('Kolmogorov length (µm) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 / (1000 * B3)
    B6 = B2 * B5
    B7 = B4 / 1000000
    B8 = 1000 * sqrt(B7 / B6)
    B9 = (B7 * B6) ** 0.25
    B10 = 1000000 * (B7 ** 3 / B6) ** 0.25
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Liquid power (W)', 'Kolmogorov length (µm)', levels, 'Local multiplier (–)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Liquid power (W)')
ax.set_ylabel('Kolmogorov length (µm)')
ax.set_title("MIX06 · Example 2")
ax.legend(title='Local multiplier (–)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
