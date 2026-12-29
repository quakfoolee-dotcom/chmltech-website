"""Run with Python 3 and matplotlib in the folder containing FLD18.py."""
from FLD18 import solve
import matplotlib.pyplot as plt
xs = [2400.0 if i == 80 else 1650.0 + (2400.0 - 1650.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 2250.0 if i == 4 else 1750.0 + (2250.0 - 1750.0)*i/4
    ys = [solve(x,setting,45.0,60.0)['Standardized discrepancy (–)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Predicted drop (Pa)', ylabel='Standardized discrepancy (–)',title="FLD18 · Case A background conditions")
ax.legend(title='Observed drop (Pa)')
ax.grid(alpha=0.25)
fig.savefig("FLD18_result.png",dpi=160)
plt.show()
