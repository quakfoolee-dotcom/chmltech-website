from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.0  # Speed (1/s)
B2 = 0.25  # Diameter (m)
B3 = 2.0  # Power number (–)
B4 = 0.6  # Pumping number (–)
B5 = B3 * 1000 * B1 ** 3 * B2 ** 5  # Power (W)
B6 = B4 * B1 * B2 ** 3  # Discharge (m³/s)
B7 = B5 / (2 * pi * B1)  # Torque (N m)
B8 = pi * B1 * B2  # Tip speed (m/s)
B9 = B5 / B6  # Specific pumping work (J/m³)
B10 = 1000 / B9  # Pumping per watt (L/J)

print('Power (W) = ', format(B5, ".8g"), sep="")
print('Discharge (m³/s) = ', format(B6, ".8g"), sep="")
print('Torque (N m) = ', format(B7, ".8g"), sep="")
print('Tip speed (m/s) = ', format(B8, ".8g"), sep="")
print('Specific pumping work (J/m³) = ', format(B9, ".8g"), sep="")
print('Pumping per watt (L/J) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B3 * 1000 * B1 ** 3 * B2 ** 5
    B6 = B4 * B1 * B2 ** 3
    B7 = B5 / (2 * pi * B1)
    B8 = pi * B1 * B2
    B9 = B5 / B6
    B10 = 1000 / B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Speed (1/s)', 'Pumping per watt (L/J)', levels, 'Diameter (m)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Speed (1/s)')
ax.set_ylabel('Pumping per watt (L/J)')
ax.set_title("MIX04 · Example 1")
ax.legend(title='Diameter (m)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
