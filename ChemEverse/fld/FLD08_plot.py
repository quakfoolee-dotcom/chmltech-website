"""Run with Python 3 and matplotlib in the folder containing FLD08.py."""
from FLD08 import solve
import matplotlib.pyplot as plt
xs = [160.0 if i == 80 else 15.0 + (160.0 - 15.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 6.0 if i == 4 else 1.0 + (6.0 - 1.0)*i/4
    ys = [solve(x,setting,2200.0,10.0)['Solids head (kPa)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Solids flux (kg/m²/s)', ylabel='Solids head (kPa)',title="FLD08 · Case A background conditions")
ax.legend(title='Net solids speed (m/s)')
ax.grid(alpha=0.25)
fig.savefig("FLD08_result.png",dpi=160)
plt.show()
