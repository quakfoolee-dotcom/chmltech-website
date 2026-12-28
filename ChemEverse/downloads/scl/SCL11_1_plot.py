from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 6.0  # Required permeate (m³/h)
B2 = 2.0  # Cake resistance (10¹²/m)
B3 = 150.0  # Pressure difference (kPa)
B4 = 2.0  # Viscosity (mPa s)
B5 = 1.5 + B2  # Total resistance (10¹²/m)
B6 = B3 * 1000 / (B4 * 0.001 * B5 * 10 ** 12)  # Darcy flux (m/s)
B7 = B6 * 3600000  # Instantaneous flux (L/m²/h)
B8 = 0.8 * B7  # Effective flux (L/m²/h)
B9 = 1000 * B1 * 1.5 / (B8 * B5)  # Clean area equivalent (m²)
B10 = 1000 * B1 / B8  # Required installed area (m²)

print('Total resistance (10¹²/m) = ', format(B5, ".8g"), sep="")
print('Darcy flux (m/s) = ', format(B6, ".8g"), sep="")
print('Instantaneous flux (L/m²/h) = ', format(B7, ".8g"), sep="")
print('Effective flux (L/m²/h) = ', format(B8, ".8g"), sep="")
print('Clean area equivalent (m²) = ', format(B9, ".8g"), sep="")
print('Required installed area (m²) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = 1.5 + B2
    B6 = B3 * 1000 / (B4 * 0.001 * B5 * 10 ** 12)
    B7 = B6 * 3600000
    B8 = 0.8 * B7
    B9 = 1000 * B1 * 1.5 / (B8 * B5)
    B10 = 1000 * B1 / B8
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 1.0, 21.0, 37)
levels = window(B2, 0.5, 4.5, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Required permeate (m³/h)', 'Required installed area (m²)', levels, 'Cake resistance (10¹²/m)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Required permeate (m³/h)')
ax.set_ylabel('Required installed area (m²)')
ax.set_title("SCL11 · Example 1")
ax.legend(title='Cake resistance (10¹²/m)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
