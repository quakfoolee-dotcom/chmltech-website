# GAI03_2 · Challenge the top hit
from math import sqrt, exp, floor, log

a = 5  # First coordinate (–), range 0 to 5
b = 0  # Second coordinate (–), range 0 to 5
c = 0  # Exact tag (0 or 1), range 0 to 1
d = 0.25  # Tag weight (fraction), range 0 to 1
if type(a) not in (int, float) or not 0 <= a <= 5:
    raise ValueError('Check a type and range')
position = (a - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 0 <= b <= 5:
    raise ValueError('Check b type and range')
position = (b - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for b')
if type(c) not in (int, float) or not 0 <= c <= 1:
    raise ValueError('Check c type and range')
position = (c - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for c')
if type(d) not in (int, float) or not 0 <= d <= 1:
    raise ValueError('Check d type and range')
position = (d - (0)) / 0.05
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.05 for d')

result_1 = (1 if (a + b) > 0 else 0)  # Valid vector
result_2 = ((a / sqrt(((a ** 2) + (b ** 2)))) if (a + b) > 0 else 0)  # Cosine
result_3 = (((((1 - d) * a) / sqrt(((a ** 2) + (b ** 2)))) + (d * c)) if (a + b) > 0 else 0)  # Mixed score
print('Valid vector', format(result_1, '.0f'), '0 or 1')
print('Cosine', format(result_2, '.3f'), '–')
print('Mixed score', format(result_3, '.3f'), '–')
