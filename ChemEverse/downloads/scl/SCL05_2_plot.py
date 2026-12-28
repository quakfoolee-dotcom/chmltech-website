from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.5  # Scale factor (–)
B2 = 370.0  # Pilot speed (rpm)
B3 = 0.23  # Pilot rotor diameter (m)
B4 = 0.595  # Pumping number (–)
B5 = B1 * B3  # Large rotor diameter (m)
B6 = B2 / 60 * B1 ** (-2 / 3)  # Shaft frequency (1/s)
B7 = 1.3 * B6 ** 3 * B5 ** 5  # Fluid power (kW)
B8 = B4 * B6 * B5 ** 3  # Pumped flow (m³/s)
B9 = pi / 4 * (3 * B5) ** 3  # Working volume (m³)
B10 = 4 * B9 / B8  # Four turnovers (s)

print('Large rotor diameter (m) = ', format(B5, ".8g"), sep="")
print('Shaft frequency (1/s) = ', format(B6, ".8g"), sep="")
print('Fluid power (kW) = ', format(B7, ".8g"), sep="")
print('Pumped flow (m³/s) = ', format(B8, ".8g"), sep="")
print('Working volume (m³) = ', format(B9, ".8g"), sep="")
print('Four turnovers (s) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 * B3
    B6 = B2 / 60 * B1 ** (-2 / 3)
    B7 = 1.3 * B6 ** 3 * B5 ** 5
    B8 = B4 * B6 * B5 ** 3
    B9 = pi / 4 * (3 * B5) ** 3
    B10 = 4 * B9 / B8
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 1.0, 11.0, 37)
levels = window(B2, 100.0, 500.0, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Scale factor (–)', 'Four turnovers (s)', levels, 'Pilot speed (rpm)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Scale factor (–)')
ax.set_ylabel('Four turnovers (s)')
ax.set_title("SCL05 · Example 2")
ax.legend(title='Pilot speed (rpm)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
