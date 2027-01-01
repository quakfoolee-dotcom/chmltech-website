# GAI08_1 · Silent conversion
from math import sqrt, exp, floor, log

a = 1  # Defect selector (code), range 0 to 5
b = 5  # Test selector (case), range 1 to 6
if type(a) not in (int, float) or not 0 <= a <= 5:
    raise ValueError('Check a type and range')
position = (a - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 1 <= b <= 6:
    raise ValueError('Check b type and range')
position = (b - (1)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for b')

result_1 = (0 if a == 0 else ((1 if b == 5 else 0) if a == 1 else ((0 if b == 5 else 1) if a == 2 else ((1 if b == 2 else 0) if a == 3 else ((0 if (b == 3 or b == 5) else 1) if a == 4 else (1 if b == 3 else 0))))))  # Selected test failed
result_2 = (0 if a == 0 else (5 if a == 2 else (4 if a == 4 else 1)))  # Failed tests
result_3 = (6 - (0 if a == 0 else (5 if a == 2 else (4 if a == 4 else 1))))  # Passed tests
print('Selected test failed', format(result_1, '.0f'), 'flag')
print('Failed tests', format(result_2, '.0f'), 'of 6')
print('Passed tests', format(result_3, '.0f'), 'of 6')
