"""Run with Python 3 and matplotlib in the folder containing FLD17.py."""
from FLD17 import solve
import matplotlib.pyplot as plt
xs = [100.0 if i == 80 else 2.0 + (100.0 - 2.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 5.0 if i == 4 else 1.4 + (5.0 - 1.4)*i/4
    ys = [solve(x,setting,2000.0,2.0)['Fine-grid GCI (%)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Medium minus fine (Pa)', ylabel='Fine-grid GCI (%)',title="FLD17 · Case A background conditions")
ax.legend(title='Ratio of successive differences (–)')
ax.grid(alpha=0.25)
fig.savefig("FLD17_result.png",dpi=160)
plt.show()
