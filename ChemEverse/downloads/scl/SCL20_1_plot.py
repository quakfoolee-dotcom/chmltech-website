from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 20000.0  # Working volume (L)
B2 = 6.0  # Feed solids (%)
B3 = 30.0  # Net permeate flux (L/m²/h)
B4 = 600.0  # Dryer evaporation rate (kg/h)
B5 = B1 * B2 / 100  # Dry solids (kg)
B6 = B5 / 0.2  # Concentrate mass (kg)
B7 = B1 - B6  # Permeate removed (L)
B8 = B7 / (100 * B3)  # Filtration time (h)
B9 = (B6 - B5 / 0.95) / B4  # Drying time (h)
B10 = 2 + B8 + B9  # Serial cycle time (h)

print('Dry solids (kg) = ', format(B5, ".8g"), sep="")
print('Concentrate mass (kg) = ', format(B6, ".8g"), sep="")
print('Permeate removed (L) = ', format(B7, ".8g"), sep="")
print('Filtration time (h) = ', format(B8, ".8g"), sep="")
print('Drying time (h) = ', format(B9, ".8g"), sep="")
print('Serial cycle time (h) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 * B2 / 100
    B6 = B5 / 0.2
    B7 = B1 - B6
    B8 = B7 / (100 * B3)
    B9 = (B6 - B5 / 0.95) / B4
    B10 = 2 + B8 + B9
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 4000.0, 24000.0, 37)
levels = window(B2, 2.0, 10.0, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Working volume (L)', 'Serial cycle time (h)', levels, 'Feed solids (%)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Working volume (L)')
ax.set_ylabel('Serial cycle time (h)')
ax.set_title("SCL20 · Example 1")
ax.legend(title='Feed solids (%)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
