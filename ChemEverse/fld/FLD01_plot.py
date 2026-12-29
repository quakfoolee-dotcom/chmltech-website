"""Run with Python 3 and matplotlib in the folder containing FLD01.py."""
from FLD01 import solve
import matplotlib.pyplot as plt
xs = [180.0 if i == 80 else 20.0 + (180.0 - 20.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 0.4 if i == 4 else 0.08 + (0.4 - 0.08)*i/4
    ys = [solve(x,setting,2500.0,0.45)['Bed pressure drop (kPa)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Dry inventory (kg)', ylabel='Bed pressure drop (kPa)',title="FLD01 · Case A background conditions")
ax.legend(title='Column area (m²)')
ax.grid(alpha=0.25)
fig.savefig("FLD01_result.png",dpi=160)
plt.show()
