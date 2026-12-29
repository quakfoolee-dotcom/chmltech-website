"""Run with Python 3 and matplotlib in the folder containing FLD20.py."""
from FLD20 import solve
import matplotlib.pyplot as plt
xs = [60.0 if i == 80 else 12.0 + (60.0 - 12.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 99.9 if i == 4 else 96.0 + (99.9 - 96.0)*i/4
    ys = [solve(1.0,setting,x,5.0)['Specific electricity (kWh/t)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Riser solids flux (kg/m²/s)', ylabel='Specific electricity (kWh/t)',title="FLD20 · Case A background conditions")
ax.legend(title='Cyclone recovery (%)')
ax.grid(alpha=0.25)
fig.savefig("FLD20_result.png",dpi=160)
plt.show()
