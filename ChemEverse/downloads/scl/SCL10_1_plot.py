from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.35  # Rotor diameter (m)
B2 = 150.0  # Particle diameter (µm)
B3 = 6.0  # Solids per 100 kg liquid (kg)
B4 = 5.0  # Geometry constant (–)
B5 = B2 / 1000000  # Particle size (m)
B6 = B5 ** 0.2  # Size factor (m⁰·²)
B7 = B3 ** 0.13  # Loading factor (–)
B8 = B1 ** (-0.85)  # Rotor factor (m⁻⁰·⁸⁵)
B9 = B4 * 1e-06 ** 0.1 * (9.81 * 1.5) ** 0.45 * B6 * B7 * B8  # Just-suspended frequency (1/s)
B10 = 60 * B9  # Just-suspended speed (rpm)

print('Particle size (m) = ', format(B5, ".8g"), sep="")
print('Size factor (m⁰·²) = ', format(B6, ".8g"), sep="")
print('Loading factor (–) = ', format(B7, ".8g"), sep="")
print('Rotor factor (m⁻⁰·⁸⁵) = ', format(B8, ".8g"), sep="")
print('Just-suspended frequency (1/s) = ', format(B9, ".8g"), sep="")
print('Just-suspended speed (rpm) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B2 / 1000000
    B6 = B5 ** 0.2
    B7 = B3 ** 0.13
    B8 = B1 ** (-0.85)
    B9 = B4 * 1e-06 ** 0.1 * (9.81 * 1.5) ** 0.45 * B6 * B7 * B8
    B10 = 60 * B9
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 0.15, 0.95, 37)
levels = window(B2, 50.0, 450.0, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Rotor diameter (m)', 'Just-suspended speed (rpm)', levels, 'Particle diameter (µm)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Rotor diameter (m)')
ax.set_ylabel('Just-suspended speed (rpm)')
ax.set_title("SCL10 · Example 1")
ax.legend(title='Particle diameter (µm)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
