from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 50.0  # Strain rate (1/s)
B2 = 1000.0  # Diffusivity (µm²/s)
B3 = 300.0  # Initial thickness (µm)
B4 = 110.0  # Exposure (ms)
B5 = sqrt(B2 / B1)  # Diffusion scale (µm)
B6 = B1 * B3 ** 2 / B2  # Initial Péclet number (–)
B7 = B1 * B4 / 1000  # Accumulated strain (–)
B8 = B3 * exp(-B7)  # Advective width (µm)
B9 = 1000 * log(B3 / B5) / B1  # Crossover time (ms)
B10 = B4 / B9  # Exposure ratio (–)

print('Diffusion scale (µm) = ', format(B5, ".8g"), sep="")
print('Initial Péclet number (–) = ', format(B6, ".8g"), sep="")
print('Accumulated strain (–) = ', format(B7, ".8g"), sep="")
print('Advective width (µm) = ', format(B8, ".8g"), sep="")
print('Crossover time (ms) = ', format(B9, ".8g"), sep="")
print('Exposure ratio (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = sqrt(B2 / B1)
    B6 = B1 * B3 ** 2 / B2
    B7 = B1 * B4 / 1000
    B8 = B3 * exp(-B7)
    B9 = 1000 * log(B3 / B5) / B1
    B10 = B4 / B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Strain rate (1/s)', 'Exposure ratio (–)', levels, 'Diffusivity (µm²/s)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Strain rate (1/s)')
ax.set_ylabel('Exposure ratio (–)')
ax.set_title("MIX09 · Example 1")
ax.legend(title='Diffusivity (µm²/s)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
