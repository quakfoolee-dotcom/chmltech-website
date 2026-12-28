from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 3.0  # Speed (1/s)
B2 = 0.25  # Rotor diameter (m)
B3 = 0.3  # Swirl fraction (–)
B4 = 15.0  # Discharge (L/s)
B5 = B2 / 2  # Radius (m)
B6 = 2 * pi * B1 * B5  # Tip speed (m/s)
B7 = B3 * B6  # Tangential speed (m/s)
B8 = B5 * B7  # Specific angular momentum (m²/s)
B9 = B4 * B8  # Fluid torque (N m)
B10 = 2 * pi * B1 * B9  # Fluid power (W)

print('Radius (m) = ', format(B5, ".8g"), sep="")
print('Tip speed (m/s) = ', format(B6, ".8g"), sep="")
print('Tangential speed (m/s) = ', format(B7, ".8g"), sep="")
print('Specific angular momentum (m²/s) = ', format(B8, ".8g"), sep="")
print('Fluid torque (N m) = ', format(B9, ".8g"), sep="")
print('Fluid power (W) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B2 / 2
    B6 = 2 * pi * B1 * B5
    B7 = B3 * B6
    B8 = B5 * B7
    B9 = B4 * B8
    B10 = 2 * pi * B1 * B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Speed (1/s)', 'Fluid power (W)', levels, 'Rotor diameter (m)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Speed (1/s)')
ax.set_ylabel('Fluid power (W)')
ax.set_title("MIX02 · Example 1")
ax.legend(title='Rotor diameter (m)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
