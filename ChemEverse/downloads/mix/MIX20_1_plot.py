from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1.9  # Proposed speed (1/s)
B2 = 0.6  # Impeller diameter (m)
B3 = 0.8  # Pilot torque (N m)
B4 = 8  # Heater duty (kW)
B5 = 2 * pi * B3 / (1000 * 5 ** 2 * 0.2 ** 5)  # Pilot power number (–)
B6 = B5 * B1 ** 3 * B2 ** 5  # Large power (kW)
B7 = 0.5 * B1 * B2 ** 3  # Circulation (m³/s)
B8 = 4 * 5 / B7  # Tracer endpoint (s)
B9 = B4 / (4 * 1000 * 0.01 * B7)  # Thermal spread (K)
B10 = max(B6 / 2, B8 / 180, B9 / 2, 1.8 / B1)  # Limiting load (–)

print('Pilot power number (–) = ', format(B5, ".8g"), sep="")
print('Large power (kW) = ', format(B6, ".8g"), sep="")
print('Circulation (m³/s) = ', format(B7, ".8g"), sep="")
print('Tracer endpoint (s) = ', format(B8, ".8g"), sep="")
print('Thermal spread (K) = ', format(B9, ".8g"), sep="")
print('Limiting load (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = 2 * pi * B3 / (1000 * 5 ** 2 * 0.2 ** 5)
    B6 = B5 * B1 ** 3 * B2 ** 5
    B7 = 0.5 * B1 * B2 ** 3
    B8 = 4 * 5 / B7
    B9 = B4 / (4 * 1000 * 0.01 * B7)
    B10 = max(B6 / 2, B8 / 180, B9 / 2, 1.8 / B1)
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.75, 0.8, 1, 1.3, 1.4)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Proposed speed (1/s)', 'Limiting load (–)', levels, 'Impeller diameter (m)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Proposed speed (1/s)')
ax.set_ylabel('Limiting load (–)')
ax.set_title("MIX20 · Example 1")
ax.legend(title='Impeller diameter (m)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
