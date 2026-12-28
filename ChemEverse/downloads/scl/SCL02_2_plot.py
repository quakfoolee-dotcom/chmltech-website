from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.75  # Shaft frequency (1/s)
B2 = 0.37  # Rotor diameter (m)
B3 = 930.0  # Liquid density (kg/m³)
B4 = 120.0  # Liquid power (W)
B5 = B1 * B2  # Velocity scale (m/s)
B6 = B3 * B5 ** 2  # Inertial stress scale (Pa)
B7 = B1 * B2 ** 3  # Flow scale (m³/s)
B8 = B6 * B7  # Reference power (W)
B9 = B4 / (2 * pi * B1)  # Liquid torque (N m)
B10 = B4 / B8  # Power number (–)

print('Velocity scale (m/s) = ', format(B5, ".8g"), sep="")
print('Inertial stress scale (Pa) = ', format(B6, ".8g"), sep="")
print('Flow scale (m³/s) = ', format(B7, ".8g"), sep="")
print('Reference power (W) = ', format(B8, ".8g"), sep="")
print('Liquid torque (N m) = ', format(B9, ".8g"), sep="")
print('Power number (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 * B2
    B6 = B3 * B5 ** 2
    B7 = B1 * B2 ** 3
    B8 = B6 * B7
    B9 = B4 / (2 * pi * B1)
    B10 = B4 / B8
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 1.0, 6.0, 37)
levels = window(B2, 0.1, 0.5, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Shaft frequency (1/s)', 'Power number (–)', levels, 'Rotor diameter (m)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Shaft frequency (1/s)')
ax.set_ylabel('Power number (–)')
ax.set_title("SCL02 · Example 2")
ax.legend(title='Rotor diameter (m)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
