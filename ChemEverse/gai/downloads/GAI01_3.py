# GAI01_3 · Stop the guarantee
from math import sqrt, exp, floor, log

a = 0  # Other label errors (claims), range 0 to 7
b = 1  # Critical overclaims (claims), range 0 to 3
if type(a) not in (int, float) or not 0 <= a <= 7:
    raise ValueError('Check a type and range')
position = (a - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 0 <= b <= 3:
    raise ValueError('Check b type and range')
position = (b - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for b')

result_1 = ((10 - a) - b)  # Correct labels
result_2 = (10 * ((10 - a) - b))  # Accuracy
result_3 = (1 if b > 0 else 0)  # Critical hold
print('Correct labels', format(result_1, '.0f'), 'claims')
print('Accuracy', format(result_2, '.0f'), '%')
print('Critical hold', format(result_3, '.0f'), '0 or 1')
