"""Run with Python 3 and matplotlib in the folder containing FLD03.py."""
from FLD03 import solve
import matplotlib.pyplot as plt
xs = [400.0 if i == 80 else 40.0 + (400.0 - 40.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 3200.0 if i == 4 else 800.0 + (3200.0 - 800.0)*i/4
    ys = [solve(x,setting,1.2,18.0)['Terminal speed (m/s)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Sphere diameter (µm)', ylabel='Terminal speed (m/s)',title="FLD03 · Case A background conditions")
ax.legend(title='Solid density (kg/m³)')
ax.grid(alpha=0.25)
fig.savefig("FLD03_result.png",dpi=160)
plt.show()
