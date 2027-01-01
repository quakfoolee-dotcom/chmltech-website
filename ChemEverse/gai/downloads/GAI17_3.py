# GAI17_3 · Perfect by selection
from math import sqrt, exp, floor, log

a = 12  # A attempted (questions), range 0 to 12
b = 2  # A incorrect (questions), range 0 to 12
c = 2  # B attempted (questions), range 0 to 12
d = 0  # B incorrect (questions), range 0 to 12
if type(a) not in (int, float) or not 0 <= a <= 12:
    raise ValueError('Check a type and range')
position = (a - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 0 <= b <= 12:
    raise ValueError('Check b type and range')
position = (b - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for b')
if type(c) not in (int, float) or not 0 <= c <= 12:
    raise ValueError('Check c type and range')
position = (c - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for c')
if type(d) not in (int, float) or not 0 <= d <= 12:
    raise ValueError('Check d type and range')
position = (d - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for d')

result_1 = ((100 * a) / 12)  # A coverage
result_2 = (((100 * (a - b)) / 12) if b <= a else (-1))  # A yield
result_3 = ((100 * c) / 12)  # B coverage
result_4 = (((100 * (c - d)) / 12) if d <= c else (-1))  # B yield
print('A coverage', format(result_1, '.1f'), '%')
print('A yield', '-1' if result_2 == -1 else format(result_2, '.1f'), '%')
print('B coverage', format(result_3, '.1f'), '%')
print('B yield', '-1' if result_4 == -1 else format(result_4, '.1f'), '%')
