from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5.0  # Heat input (kW)
B2 = 0.5  # Exchange rate (kg/s)
B3 = 1.5  # Cooler conductance (kW/K)
B4 = 25.0  # Coolant temperature (°C)
B5 = 4 * B2  # Exchange conductance (kW/K)
B6 = B1 / B5  # Local rise (K)
B7 = B1 / B3  # Cooler approach (K)
B8 = B4 + B7  # Cooled zone (°C)
B9 = B8 + B6 / 2  # Mean temperature (°C)
B10 = B8 + B6  # Hot zone (°C)

print('Exchange conductance (kW/K) = ', format(B5, ".8g"), sep="")
print('Local rise (K) = ', format(B6, ".8g"), sep="")
print('Cooler approach (K) = ', format(B7, ".8g"), sep="")
print('Cooled zone (°C) = ', format(B8, ".8g"), sep="")
print('Mean temperature (°C) = ', format(B9, ".8g"), sep="")
print('Hot zone (°C) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = 4 * B2
    B6 = B1 / B5
    B7 = B1 / B3
    B8 = B4 + B7
    B9 = B8 + B6 / 2
    B10 = B8 + B6
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Heat input (kW)', 'Hot zone (°C)', levels, 'Exchange rate (kg/s)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Heat input (kW)')
ax.set_ylabel('Hot zone (°C)')
ax.set_title("MIX17 · Example 1")
ax.legend(title='Exchange rate (kg/s)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
