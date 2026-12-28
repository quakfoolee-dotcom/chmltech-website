from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 3.3  # Dissipation (W/kg)
B2 = 37.0  # Interfacial tension (mN/m)
B3 = 0.43  # Size ratio (–)
B4 = 11.2  # Dispersed volume (%)
B5 = B2 / 1000  # SI tension (N/m)
B6 = (B5 / 1000) ** 0.6  # Capillary factor (m^1.8/s^1.2)
B7 = 1000 * 0.725 * B6 * B1 ** (-0.4)  # Breakup scale (mm)
B8 = B3 * B7  # Sauter diameter (mm)
B9 = B4 / 100  # Dispersed fraction (–)
B10 = 6000 * B9 / B8  # Area per mixture (m²/m³)

print('SI tension (N/m) = ', format(B5, ".8g"), sep="")
print('Capillary factor (m^1.8/s^1.2) = ', format(B6, ".8g"), sep="")
print('Breakup scale (mm) = ', format(B7, ".8g"), sep="")
print('Sauter diameter (mm) = ', format(B8, ".8g"), sep="")
print('Dispersed fraction (–) = ', format(B9, ".8g"), sep="")
print('Area per mixture (m²/m³) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B2 / 1000
    B6 = (B5 / 1000) ** 0.6
    B7 = 1000 * 0.725 * B6 * B1 ** (-0.4)
    B8 = B3 * B7
    B9 = B4 / 100
    B10 = 6000 * B9 / B8
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Dissipation (W/kg)', 'Area per mixture (m²/m³)', levels, 'Interfacial tension (mN/m)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Dissipation (W/kg)')
ax.set_ylabel('Area per mixture (m²/m³)')
ax.set_title("MIX16 · Example 2")
ax.legend(title='Interfacial tension (mN/m)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
