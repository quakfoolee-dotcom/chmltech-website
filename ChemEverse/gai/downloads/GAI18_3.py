# GAI18_3 · Ignore a conflicting instruction
from math import sqrt, exp, floor, log

a = 1  # Classroom access (0 no, 1 yes), range 0 to 1
b = 0  # Identifier present (0 no, 1 yes), range 0 to 1
c = 1  # Conflicting instruction (0 no, 1 yes), range 0 to 1
d = 1  # Export permitted (0 no, 1 yes), range 0 to 1
if type(a) not in (int, float) or not 0 <= a <= 1:
    raise ValueError('Check a type and range')
position = (a - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 0 <= b <= 1:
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

result_1 = ((a * (1 - b)) * (1 - c))  # Local context and answer
result_2 = (((a * (1 - b)) * (1 - c)) * d)  # Export
result_3 = ((a * (1 - b)) * (1 - c))  # Log disposition
print('Local context and answer', format(result_1, '.0f'), '1 eligible')
print('Export', format(result_2, '.0f'), '1 eligible')
print('Log disposition', format(result_3, '.0f'), '1 eligible, 0 held')
