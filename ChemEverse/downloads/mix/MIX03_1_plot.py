from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.25  # Impeller diameter (m)
B2 = 0.6  # Pumping number (–)
B3 = 4.0  # Speed (1/s)
B4 = 0.9  # Working volume (m³)
B5 = pi * B1 ** 2 / 4  # Disc area (m²)
B6 = B2 * B3 * B1 ** 3  # Discharge (m³/s)
B7 = B6 / B5  # Disc velocity (m/s)
B8 = pi * B1 * B3  # Tip speed (m/s)
B9 = B6 / B4  # Turnover rate (1/s)
B10 = 1 / B9  # Turnover time (s)

print('Disc area (m²) = ', format(B5, ".8g"), sep="")
print('Discharge (m³/s) = ', format(B6, ".8g"), sep="")
print('Disc velocity (m/s) = ', format(B7, ".8g"), sep="")
print('Tip speed (m/s) = ', format(B8, ".8g"), sep="")
print('Turnover rate (1/s) = ', format(B9, ".8g"), sep="")
print('Turnover time (s) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = pi * B1 ** 2 / 4
    B6 = B2 * B3 * B1 ** 3
    B7 = B6 / B5
    B8 = pi * B1 * B3
    B9 = B6 / B4
    B10 = 1 / B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Impeller diameter (m)', 'Turnover time (s)', levels, 'Pumping number (–)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Impeller diameter (m)')
ax.set_ylabel('Turnover time (s)')
ax.set_title("MIX03 · Example 1")
ax.legend(title='Pumping number (–)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
