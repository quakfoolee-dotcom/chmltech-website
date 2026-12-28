from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.5  # Speed (1/s)
B2 = 1.1  # Viscosity (Pa s)
B3 = 0.22  # Diameter (m)
B4 = 60.0  # Laminar coefficient (–)
B5 = 1000 * B1 * B3 ** 2 / B2  # Reynolds number (–)
B6 = B4 / B5  # Viscous contribution (–)
B7 = B6 + 1.2  # Blended power number (–)
B8 = 100 * B6 / B7  # Viscous share (%)
B9 = B7 * 1000 * B1 ** 3 * B3 ** 5  # Power (W)
B10 = B9 / (2 * pi * B1)  # Torque (N m)

print('Reynolds number (–) = ', format(B5, ".8g"), sep="")
print('Viscous contribution (–) = ', format(B6, ".8g"), sep="")
print('Blended power number (–) = ', format(B7, ".8g"), sep="")
print('Viscous share (%) = ', format(B8, ".8g"), sep="")
print('Power (W) = ', format(B9, ".8g"), sep="")
print('Torque (N m) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = 1000 * B1 * B3 ** 2 / B2
    B6 = B4 / B5
    B7 = B6 + 1.2
    B8 = 100 * B6 / B7
    B9 = B7 * 1000 * B1 ** 3 * B3 ** 5
    B10 = B9 / (2 * pi * B1)
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Speed (1/s)', 'Torque (N m)', levels, 'Viscosity (Pa s)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Speed (1/s)')
ax.set_ylabel('Torque (N m)')
ax.set_title("MIX05 · Example 1")
ax.legend(title='Viscosity (Pa s)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
