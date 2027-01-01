# GAI20_3 · Missing quality evidence
from math import sqrt, exp, floor, log

a = 990  # RO inlet (m³/d), range 600 to 1200
b = 75  # Recovery (%), range 50 to 100
c = 740  # Quantity target (m³/d), range 500 to 950
d = 0  # Quality evidence available (0 no, 1 yes), range 0 to 1
if type(a) not in (int, float) or not 600 <= a <= 1200:
    raise ValueError('Check a type and range')
position = (a - (600)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 50 <= b <= 100:
    raise ValueError('Check b type and range')
position = (b - (50)) / 0.01
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.01 for b')
if type(c) not in (int, float) or not 500 <= c <= 950:
    raise ValueError('Check c type and range')
position = (c - (500)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for c')
if type(d) not in (int, float) or not 0 <= d <= 1:
    raise ValueError('Check d type and range')
position = (d - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for d')

result_1 = ((a * b) / 100)  # Delivery
result_2 = (((a * b) / 100) - c)  # Margin
result_3 = ((100 * c) / a)  # Break-even recovery
result_4 = d  # Quality review
print('Delivery', format(result_1, '.4f').rstrip('0') if 1e-10 < abs(result_2) < 0.1 else format(result_1, '.1f'), 'm³/d')
print('Margin', format(result_2, '.4f').rstrip('0') if 1e-10 < abs(result_2) < 0.1 else format(result_2, '.1f'), 'm³/d')
print('Break-even recovery', format(result_3, '.2f'), '%')
print('Quality review', format(result_4, '.0f'), '0 request records, 1 examine')
