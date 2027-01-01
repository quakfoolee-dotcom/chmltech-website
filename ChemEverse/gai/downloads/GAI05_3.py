# GAI05_3 · Reject false completeness
from math import sqrt, exp, floor, log

a = 2  # New passes (requests), range 0 to 2
b = 1  # New failures (requests), range 0 to 4
if type(a) not in (int, float) or not 0 <= a <= 2:
    raise ValueError('Check a type and range')
position = (a - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 0 <= b <= 4:
    raise ValueError('Check b type and range')
position = (b - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for b')

result_1 = (400 / 6)  # A pass rate
result_2 = ((100 * ((4 + a) - b)) / 6)  # Revised pass rate
result_3 = ((100 * (a - b)) / 6)  # Change
print('A pass rate', format(result_1, '.1f'), '%')
print('Revised pass rate', format(result_2, '.1f'), '%')
print('Change', format(result_3, '+.1f') if result_3 else '0.0', 'pp')
