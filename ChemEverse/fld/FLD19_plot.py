"""Run with Python 3 and matplotlib in the folder containing FLD19.py."""
from FLD19 import solve
import matplotlib.pyplot as plt
xs = [800.0 if i == 80 else 100.0 + (800.0 - 100.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 32.0 if i == 4 else 14.0 + (32.0 - 14.0)*i/4
    ys = [solve(x,setting,1.4,30.0)['Surrogate gas speed (m/s)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Reference diameter (µm)', ylabel='Surrogate gas speed (m/s)',title="FLD19 · Case A background conditions")
ax.legend(title='Surrogate viscosity (µPa s)')
ax.grid(alpha=0.25)
fig.savefig("FLD19_result.png",dpi=160)
plt.show()
