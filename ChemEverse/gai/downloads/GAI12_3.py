# GAI12_3 · Obsolete prediction
from math import sqrt, exp, floor, log

a = 1  # Target issue (code), range 0 to 2
b = 2  # Delivery issue (code), range 0 to 2
c = 1  # Basis confirmed (flag), range 0 to 1
d = 0  # Quality evidence complete (flag), range 0 to 1
if type(a) not in (int, float) or not 0 <= a <= 2:
    raise ValueError('Check a type and range')
position = (a - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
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

result_1 = (1 if (a == 1 and b == 1 and c == 1) else 0)  # Margin supported
result_2 = (25 * ((((1 if a == 1 else 0) + (1 if b == 1 else 0)) + (1 if (a == 1 and b == 1 and c == 1) else 0)) + d))  # Draft support
result_3 = ((((4 - (1 if a == 1 else 0)) - (1 if b == 1 else 0)) - (1 if (a == 1 and b == 1 and c == 1) else 0)) - d)  # Claims to revise
print('Margin supported', format(result_1, '.0f'), 'flag')
print('Draft support', format(result_2, '.0f'), '%')
print('Claims to revise', format(result_3, '.0f'), 'count')
