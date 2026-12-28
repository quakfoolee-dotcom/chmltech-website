from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 3.0  # Bubble diameter (mm)
B2 = 10.0  # Gas holdup (%)
B3 = 0.3  # Liquid coefficient (mm/s)
B4 = 25.0  # Contact time (s)
B5 = B2 / 100  # Gas fraction (–)
B6 = 6000 * B5 / B1  # Area per mixture (m²/m³)
B7 = B6 / (1 - B5)  # Area per liquid (m²/m³)
B8 = B3 * B7 / 1000  # Transfer constant (1/s)
B9 = 1 / B8  # Transfer time (s)
B10 = 100 * (1 - exp(-B8 * B4))  # Gap closed (%)

print('Gas fraction (–) = ', format(B5, ".8g"), sep="")
print('Area per mixture (m²/m³) = ', format(B6, ".8g"), sep="")
print('Area per liquid (m²/m³) = ', format(B7, ".8g"), sep="")
print('Transfer constant (1/s) = ', format(B8, ".8g"), sep="")
print('Transfer time (s) = ', format(B9, ".8g"), sep="")
print('Gap closed (%) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B2 / 100
    B6 = 6000 * B5 / B1
    B7 = B6 / (1 - B5)
    B8 = B3 * B7 / 1000
    B9 = 1 / B8
    B10 = 100 * (1 - exp(-B8 * B4))
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Bubble diameter (mm)', 'Gap closed (%)', levels, 'Gas holdup (%)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Bubble diameter (mm)')
ax.set_ylabel('Gap closed (%)')
ax.set_title("MIX15 · Example 1")
ax.legend(title='Gas holdup (%)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
