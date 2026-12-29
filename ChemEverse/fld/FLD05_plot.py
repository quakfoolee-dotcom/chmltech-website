"""Run with Python 3 and matplotlib in the folder containing FLD05.py."""
from FLD05 import solve
import matplotlib.pyplot as plt
xs = [35.0 if i == 80 else 4.0 + (35.0 - 4.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 95.0 if i == 4 else 45.0 + (95.0 - 45.0)*i/4
    ys = [solve(x,setting,4.5,0.18)['Expanded bed height (m)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Superficial speed (mm/s)', ylabel='Expanded bed height (m)',title="FLD05 · Case A background conditions")
ax.legend(title='Terminal speed (mm/s)')
ax.grid(alpha=0.25)
fig.savefig("FLD05_result.png",dpi=160)
plt.show()
