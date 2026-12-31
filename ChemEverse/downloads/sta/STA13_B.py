"""ChemEverse STA13_B | Test one planned contrast
Before sampling, the team nominated the average of B and C versus standard A. Estimate its two-sided 95% interval.
Synthetic teaching data. Edit the inputs and rerun.
"""
import math
import numpy as np
from scipy import stats

# Measurements and assumptions
a = np.array([22, 24, 23, 23], dtype=float)  # Flux type A (L/(m²·h))
b = np.array([25, 28, 26, 25], dtype=float)  # Flux type B (L/(m²·h))
c = np.array([27, 29, 31, 29], dtype=float)  # Flux type C (L/(m²·h))
if not (
    a.shape == (4,) and np.all(np.isfinite(a))
    and b.shape == (4,) and np.all(np.isfinite(b))
    and c.shape == (4,) and np.all(np.isfinite(c))
    and min(len(a),len(b),len(c))>1 and sum(np.var(g) for g in (a,b,c))>0
):
    raise ValueError("Check the input values, sample size and design assumptions.")

# Work at full precision and round only the display.

# Average the independent runs within this membrane type.
am = np.mean(a)

# Average the independent runs within this membrane type.
bm = np.mean(b)

# Average the independent runs within this membrane type.
cm = np.mean(c)

# Sum squared deviations about each group mean.
sse = sum(np.sum((g-g.mean())**2) for g in (a,b,c))

# Three fitted means cost three degrees of freedom.
df = len(a)+len(b)+len(c)-3

# Pool within-group variation under equal error variance.
mse = sse/df

# Apply contrast weights of minus one, one half and one half.
contrast = (bm+cm)/2-am

# Weight each independent mean variance by the squared contrast coefficient.
se = math.sqrt(mse*(1/len(a)+.25/len(b)+.25/len(c)))

# Use the pooled error degrees of freedom for this one prespecified contrast.
margin = stats.t.ppf(.975,df)*se

# Reconcile with the corresponding Excel sheet.
print("Type A mean =", am if isinstance(am, str) else f"{am:.2f}")
print("Type B mean =", bm if isinstance(bm, str) else f"{bm:.2f}")
print("Type C mean =", cm if isinstance(cm, str) else f"{cm:.2f}")
print("Within-group SS =", sse if isinstance(sse, str) else f"{sse:.2f}")
print("Within-group degrees of freedom =", df if isinstance(df, str) else f"{df:.0f}")
print("Residual mean square =", mse if isinstance(mse, str) else f"{mse:.3f}")
print("New average minus A =", contrast if isinstance(contrast, str) else f"{contrast:.2f}")
print("Contrast SE =", se if isinstance(se, str) else f"{se:.3f}")
print("95% margin =", margin if isinstance(margin, str) else f"{margin:.2f}")

# Experiment: Raise C alone by 2 units. How much does the contrast move?
