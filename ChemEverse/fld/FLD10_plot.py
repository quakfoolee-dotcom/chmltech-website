"""Run with Python 3 and matplotlib in the folder containing FLD10.py."""
from FLD10 import solve
import matplotlib.pyplot as plt
xs = [700.0 if i == 80 else 100.0 + (700.0 - 100.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 0.8 if i == 4 else 0.02 + (0.8 - 0.02)*i/4
    ys = [solve(x,setting,1.0,0.8)['Consumption flux (mol/m²/s)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Particle size (µm)', ylabel='Consumption flux (mol/m²/s)',title="FLD10 · Case A background conditions")
ax.legend(title='Surface rate coefficient (m/s)')
ax.grid(alpha=0.25)
fig.savefig("FLD10_result.png",dpi=160)
plt.show()
