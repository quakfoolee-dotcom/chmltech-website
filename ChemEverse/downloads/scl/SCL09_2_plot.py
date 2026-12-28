from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 3.8  # Shaft frequency (1/s)
B2 = 28.0  # Yield stress (Pa)
B3 = 1.8  # Consistency (Pa s⁰·⁵)
B4 = 0.675  # Impeller diameter (m)
B5 = 11 * B1  # Representative shear rate (1/s)
B6 = B3 * sqrt(B5)  # Viscous stress (Pa)
B7 = B2 + B6  # Total shear stress (Pa)
B8 = B7 / B5  # Apparent viscosity (Pa s)
B9 = 100 * B2 / B7  # Yield contribution (%)
B10 = 1100 * B1 * B4 ** 2 / B8  # Effective Reynolds number (–)

print('Representative shear rate (1/s) = ', format(B5, ".8g"), sep="")
print('Viscous stress (Pa) = ', format(B6, ".8g"), sep="")
print('Total shear stress (Pa) = ', format(B7, ".8g"), sep="")
print('Apparent viscosity (Pa s) = ', format(B8, ".8g"), sep="")
print('Yield contribution (%) = ', format(B9, ".8g"), sep="")
print('Effective Reynolds number (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = 11 * B1
    B6 = B3 * sqrt(B5)
    B7 = B2 + B6
    B8 = B7 / B5
    B9 = 100 * B2 / B7
    B10 = 1100 * B1 * B4 ** 2 / B8
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 1.0, 9.0, 37)
levels = window(B2, 1.0, 41.0, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Shaft frequency (1/s)', 'Effective Reynolds number (–)', levels, 'Yield stress (Pa)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Shaft frequency (1/s)')
ax.set_ylabel('Effective Reynolds number (–)')
ax.set_title("SCL09 · Example 2")
ax.legend(title='Yield stress (Pa)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
