# GAI02_3 · Allow room for evidence
from math import sqrt, exp, floor, log

a = 64  # Context limit (tokens), range 40 to 96
b = 23  # Answer reserve (tokens), range 8 to 28
c = 1  # Note before table (0 or 1), range 0 to 1
if type(a) not in (int, float) or not 40 <= a <= 96:
    raise ValueError('Check a type and range')
position = (a - (40)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 8 <= b <= 28:
    raise ValueError('Check b type and range')
position = (b - (8)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for b')
if type(c) not in (int, float) or not 0 <= c <= 1:
    raise ValueError('Check c type and range')
position = (c - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for c')

result_1 = ((a - 12) - b)  # Evidence budget
result_2 = min(10, max(0, (((a - 12) - b) - (20 * c))))  # Table tokens retained
result_3 = (1 if ((a - 12) - b) >= (10 + (20 * c)) else 0)  # Intact row
print('Evidence budget', format(result_1, '.0f'), 'tokens')
print('Table tokens retained', format(result_2, '.0f'), 'tokens')
print('Intact row', format(result_3, '.0f'), '0 or 1')
