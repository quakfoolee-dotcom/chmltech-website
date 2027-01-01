# GAI16_1 · The quantity paragraph
from math import sqrt, exp, floor, log

a = 742.5  # Reported daily rate (m³/d), range 500 to 900
b = 1  # Rate evidence (0 absent, 1 design, 2 observed), range 0 to 2
c = 1  # Target of 700 resolved (0 no, 1 yes), range 0 to 1
d = 0  # Quality file complete (0 no, 1 yes), range 0 to 1
if type(a) not in (int, float) or not 500 <= a <= 900:
    raise ValueError('Check a type and range')
position = (a - (500)) / 0.5
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.5 for a')
if type(b) not in (int, float) or not 0 <= b <= 2:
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
position = (d - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for d')

result_1 = (a - 700)  # Conditional difference
result_2 = (b if c == 1 else 0)  # Permitted comparison
result_3 = (1 - d)  # Request quality file
print('Conditional difference', format(result_1, '.1f'), 'm³/d')
print('Permitted comparison', format(result_2, '.0f'), '0 hold, 1 predicted, 2 observed')
print('Request quality file', format(result_3, '.0f'), '1 yes, 0 available')
