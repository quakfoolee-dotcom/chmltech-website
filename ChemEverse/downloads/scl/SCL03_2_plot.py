from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 3.8  # Prototype to model length ratio (–)
B2 = 1.55  # Model speed (m/s)
B3 = 0.425  # Model depth (m)
B4 = 12.5  # Kinematic viscosity (mm²/s)
B5 = B1 * B3  # Prototype depth (m)
B6 = B2 * sqrt(B1)  # Prototype speed (m/s)
B7 = B6 ** 2 / (9.81 * B5)  # Squared Froude group (–)
B8 = 1000000 * B2 * B3 / B4  # Model Reynolds number (–)
B9 = B1 ** 1.5  # Reynolds ratio (–)
B10 = B8 * B9  # Prototype Reynolds number (–)

print('Prototype depth (m) = ', format(B5, ".8g"), sep="")
print('Prototype speed (m/s) = ', format(B6, ".8g"), sep="")
print('Squared Froude group (–) = ', format(B7, ".8g"), sep="")
print('Model Reynolds number (–) = ', format(B8, ".8g"), sep="")
print('Reynolds ratio (–) = ', format(B9, ".8g"), sep="")
print('Prototype Reynolds number (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 * B3
    B6 = B2 * sqrt(B1)
    B7 = B6 ** 2 / (9.81 * B5)
    B8 = 1000000 * B2 * B3 / B4
    B9 = B1 ** 1.5
    B10 = B8 * B9
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 1.0, 9.0, 37)
levels = window(B2, 0.2, 2.2, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Prototype to model length ratio (–)', 'Prototype Reynolds number (–)', levels, 'Model speed (m/s)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Prototype to model length ratio (–)')
ax.set_ylabel('Prototype Reynolds number (–)')
ax.set_title("SCL03 · Example 2")
ax.legend(title='Model speed (m/s)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
