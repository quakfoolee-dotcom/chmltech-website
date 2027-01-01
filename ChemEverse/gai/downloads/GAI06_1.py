# GAI06_1 · Extract the UF rate
from math import sqrt, exp, floor, log

a = 0  # Source status (code), range 0 to 2
b = 990  # Source flow if present (m³/d), range 0 to 1200
c = 990  # Candidate, −1 means null (unit from flag d), range -1 to 1200
d = 1  # Unit compatible (0 or 1), range 0 to 1
if type(a) not in (int, float) or not 0 <= a <= 2:
    raise ValueError('Check a type and range')
position = (a - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 0 <= b <= 1200:
    raise ValueError('Check b type and range')
position = (b - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for b')
if type(c) not in (int, float) or not -1 <= c <= 1200:
    raise ValueError('Check c type and range')
position = (c - (-1)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for c')
if type(d) not in (int, float) or not 0 <= d <= 1:
    raise ValueError('Check d type and range')
position = (d - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for d')

result_1 = (((1 if c >= 0 else 0) if a == 0 else (1 if c == (-1) else 0)) if d == 1 else 0)  # Schema passes
result_2 = (((1 if c == b else 0) if a == 0 else (1 if c == (-1) else 0)) if d == 1 else 0)  # Matches evidence
result_3 = (((1 if c == b else 0) if d == 1 else 0) if a == 0 else 0)  # Usable numeric value
print('Schema passes', format(result_1, '.0f'), '0 or 1')
print('Matches evidence', format(result_2, '.0f'), '0 or 1')
print('Usable numeric value', format(result_3, '.0f'), '0 or 1')
