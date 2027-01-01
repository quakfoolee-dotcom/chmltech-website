# GAI11_2 · Paraphrased target
from math import sqrt, exp, floor, log

a = 2  # Method (code), range 1 to 3
b = 1  # Retrieval depth (records), range 1 to 6
c = 2  # Required evidence (code), range 1 to 3
if type(a) not in (int, float) or not 1 <= a <= 3:
    raise ValueError('Check a type and range')
position = (a - (1)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 1 <= b <= 6:
    raise ValueError('Check b type and range')
position = (b - (1)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for b')
if type(c) not in (int, float) or not 1 <= c <= 3:
    raise ValueError('Check c type and range')
position = (c - (1)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for c')

result_1 = ((100 * ((1 if (c != 2 and b >= (4 if a == 2 else 1)) else 0) + (1 if (c != 1 and b >= (5 if a == 1 else (1 if a == 2 else 3))) else 0))) / (2 if c == 3 else 1))  # Recall
result_2 = ((2 if c == 3 else 1) - ((1 if (c != 2 and b >= (4 if a == 2 else 1)) else 0) + (1 if (c != 1 and b >= (5 if a == 1 else (1 if a == 2 else 3))) else 0)))  # Missing records
result_3 = (b - ((1 if (c != 2 and b >= (4 if a == 2 else 1)) else 0) + (1 if (c != 1 and b >= (5 if a == 1 else (1 if a == 2 else 3))) else 0)))  # Extra records
result_4 = (180 * b)  # Context cost
print('Recall', format(result_1, '.0f'), '%')
print('Missing records', format(result_2, '.0f'), 'count')
print('Extra records', format(result_3, '.0f'), 'count')
print('Context cost', format(result_4, '.0f'), 'tokens')
