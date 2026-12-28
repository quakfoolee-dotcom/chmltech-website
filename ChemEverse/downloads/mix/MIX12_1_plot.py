from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.3  # Fast fraction (–)
B2 = 70.0  # Slow time (s)
B3 = 10.0  # Fast time (s)
B4 = 25.0  # Sampling time (s)
B5 = B1 * B3 + (1 - B1) * B2  # Mean age at exit (s)
B6 = 2 * (B1 * B3 ** 2 + (1 - B1) * B2 ** 2)  # Raw second moment (s²)
B7 = B6 - B5 ** 2  # Time variance (s²)
B8 = B1 * (1 - exp(-B4 / B3))  # Fast contribution (–)
B9 = (1 - B1) * (1 - exp(-B4 / B2))  # Slow contribution (–)
B10 = 100 * (B8 + B9)  # Recovered tracer (%)

print('Mean age at exit (s) = ', format(B5, ".8g"), sep="")
print('Raw second moment (s²) = ', format(B6, ".8g"), sep="")
print('Time variance (s²) = ', format(B7, ".8g"), sep="")
print('Fast contribution (–) = ', format(B8, ".8g"), sep="")
print('Slow contribution (–) = ', format(B9, ".8g"), sep="")
print('Recovered tracer (%) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 * B3 + (1 - B1) * B2
    B6 = 2 * (B1 * B3 ** 2 + (1 - B1) * B2 ** 2)
    B7 = B6 - B5 ** 2
    B8 = B1 * (1 - exp(-B4 / B3))
    B9 = (1 - B1) * (1 - exp(-B4 / B2))
    B10 = 100 * (B8 + B9)
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Fast fraction (–)', 'Recovered tracer (%)', levels, 'Slow time (s)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Fast fraction (–)')
ax.set_ylabel('Recovered tracer (%)')
ax.set_title("MIX12 · Example 1")
ax.legend(title='Slow time (s)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
