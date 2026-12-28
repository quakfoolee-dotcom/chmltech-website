from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.5  # Linear scale (–)
B2 = 640.0  # Overall coefficient (W/m²/K)
B3 = 0.46  # Pilot area (m²)
B4 = 53.0  # Pilot fill (L)
B5 = B4 * B1 ** 3 / 1000  # Working volume (m³)
B6 = B3 * B1 ** 2  # Active area (m²)
B7 = B2 * B6 / 1000  # Conductance (kW/K)
B8 = 4000 * B5  # Heat capacity (kJ/K)
B9 = B8 / (60 * B7)  # Time constant (min)
B10 = B9 * log(10)  # Time to close 90% of gap (min)

print('Working volume (m³) = ', format(B5, ".8g"), sep="")
print('Active area (m²) = ', format(B6, ".8g"), sep="")
print('Conductance (kW/K) = ', format(B7, ".8g"), sep="")
print('Heat capacity (kJ/K) = ', format(B8, ".8g"), sep="")
print('Time constant (min) = ', format(B9, ".8g"), sep="")
print('Time to close 90% of gap (min) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B4 * B1 ** 3 / 1000
    B6 = B3 * B1 ** 2
    B7 = B2 * B6 / 1000
    B8 = 4000 * B5
    B9 = B8 / (60 * B7)
    B10 = B9 * log(10)
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 1.0, 11.0, 37)
levels = window(B2, 100.0, 900.0, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Linear scale (–)', 'Time to close 90% of gap (min)', levels, 'Overall coefficient (W/m²/K)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Linear scale (–)')
ax.set_ylabel('Time to close 90% of gap (min)')
ax.set_title("SCL07 · Example 2")
ax.legend(title='Overall coefficient (W/m²/K)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
