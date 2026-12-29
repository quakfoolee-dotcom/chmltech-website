"""Run with Python 3 and matplotlib in the folder containing FLD07.py."""
from FLD07 import solve
import matplotlib.pyplot as plt
xs = [240.0 if i == 80 else 40.0 + (240.0 - 40.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 650.0 if i == 4 else 250.0 + (650.0 - 250.0)*i/4
    ys = [solve(x,setting,200.0,180.0)['Confinement ratio (–)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Void diameter (mm)', ylabel='Confinement ratio (–)',title="FLD07 · Case A background conditions")
ax.legend(title='Column bore (mm)')
ax.grid(alpha=0.25)
fig.savefig("FLD07_result.png",dpi=160)
plt.show()
