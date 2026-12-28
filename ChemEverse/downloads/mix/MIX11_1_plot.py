from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.5  # Mean B (mol/m³)
B2 = 0.9  # Coefficient of variation (–)
B3 = 1.0  # Desired rate constant (1/s)
B4 = 0.2  # Side rate constant (m³/mol/s)
B5 = (B1 * B2) ** 2  # Concentration variance (mol²/m⁶)
B6 = B1 ** 2 + B5  # Second moment (mol²/m⁶)
B7 = B3 * B1  # Desired rate (mol/m³/s)
B8 = B4 * B6  # Side rate (mol/m³/s)
B9 = 100 * B7 / (B7 + B4 * B1 ** 2)  # Ideal selectivity (%)
B10 = 100 * B7 / (B7 + B8)  # Local-field selectivity (%)

print('Concentration variance (mol²/m⁶) = ', format(B5, ".8g"), sep="")
print('Second moment (mol²/m⁶) = ', format(B6, ".8g"), sep="")
print('Desired rate (mol/m³/s) = ', format(B7, ".8g"), sep="")
print('Side rate (mol/m³/s) = ', format(B8, ".8g"), sep="")
print('Ideal selectivity (%) = ', format(B9, ".8g"), sep="")
print('Local-field selectivity (%) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = (B1 * B2) ** 2
    B6 = B1 ** 2 + B5
    B7 = B3 * B1
    B8 = B4 * B6
    B9 = 100 * B7 / (B7 + B4 * B1 ** 2)
    B10 = 100 * B7 / (B7 + B8)
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Mean B (mol/m³)', 'Local-field selectivity (%)', levels, 'Coefficient of variation (–)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Mean B (mol/m³)')
ax.set_ylabel('Local-field selectivity (%)')
ax.set_title("MIX11 · Example 1")
ax.legend(title='Coefficient of variation (–)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
