from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 500.0  # Diameter (µm)
B2 = 0.25  # Impeller diameter (m)
B3 = 10.0  # Solids per 100 kg liquid (kg)
B4 = 6.0  # Speed (1/s)
B5 = B1 / 1000000  # SI diameter (m)
B6 = 9.81 * (2500 - 1000) / 1000  # Reduced gravity (m/s²)
B7 = 1e-06 ** 0.1 * B6 ** 0.45  # Fluid factor (m^0.65/s)
B8 = B5 ** 0.2 * B3 ** 0.13  # Solids factor (m^0.2)
B9 = 5 * B7 * B8 / B2 ** 0.85  # Suspension speed (1/s)
B10 = B4 / B9  # Speed ratio (–)

print('SI diameter (m) = ', format(B5, ".8g"), sep="")
print('Reduced gravity (m/s²) = ', format(B6, ".8g"), sep="")
print('Fluid factor (m^0.65/s) = ', format(B7, ".8g"), sep="")
print('Solids factor (m^0.2) = ', format(B8, ".8g"), sep="")
print('Suspension speed (1/s) = ', format(B9, ".8g"), sep="")
print('Speed ratio (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 / 1000000
    B6 = 9.81 * (2500 - 1000) / 1000
    B7 = 1e-06 ** 0.1 * B6 ** 0.45
    B8 = B5 ** 0.2 * B3 ** 0.13
    B9 = 5 * B7 * B8 / B2 ** 0.85
    B10 = B4 / B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Diameter (µm)', 'Speed ratio (–)', levels, 'Impeller diameter (m)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Diameter (µm)')
ax.set_ylabel('Speed ratio (–)')
ax.set_title("MIX14 · Example 1")
ax.legend(title='Impeller diameter (m)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
