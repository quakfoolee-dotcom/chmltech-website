# GAI09_1 · Approved requirement
from math import sqrt, exp, floor, log

a = 1  # Record A status (code), range 0 to 2
b = 0  # Record B status (code), range 0 to 2
c = 760  # Record B target (m³/d), range 600 to 800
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
if type(c) not in (int, float) or not 600 <= c <= 800:
    raise ValueError('Check c type and range')
position = (c - (600)) / 10
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 10 for c')

result_1 = ((1 if a == 1 else 0) + (1 if b == 1 else 0))  # Eligible records
result_2 = (1 if (a == 1 and b == 1 and c != 700) else 0)  # Unresolved conflict
result_3 = ((3 if (b == 1 and c != 700) else 1) if a == 1 else (2 if b == 1 else 0))  # Disposition
print('Eligible records', format(result_1, '.0f'), 'count')
print('Unresolved conflict', format(result_2, '.0f'), 'flag')
print('Disposition', format(result_3, '.0f'), 'code')
