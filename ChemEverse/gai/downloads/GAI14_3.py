# GAI14_3 · One downtime allowance
from math import sqrt, exp, floor, log

a = 990  # Daily flow to RO (m³/d), range 500 to 1200
b = 50  # UF flux (L/(m²·h)), range 20 to 80
c = 0.9  # Availability (fraction), range 0.5 to 1
d = 0.75  # RO recovery (fraction), range 0 to 1
if type(a) not in (int, float) or not 500 <= a <= 1200:
    raise ValueError('Check a type and range')
position = (a - (500)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 20 <= b <= 80:
    raise ValueError('Check b type and range')
position = (b - (20)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for b')
if type(c) not in (int, float) or not 0.5 <= c <= 1:
    raise ValueError('Check c type and range')
position = (c - (0.5)) / 0.01
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.01 for c')
if type(d) not in (int, float) or not 0 <= d <= 1:
    raise ValueError('Check d type and range')
position = (d - (0)) / 0.001
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.001 for d')

result_1 = ((1000 * a) / ((24 * b) * c))  # Active area
result_2 = (a * d)  # Delivery
result_3 = ((a * d) - 700)  # Quantity margin
result_4 = ((100 * 700) / a)  # Break-even recovery
print('Active area', format(result_1, '.1f'), 'm²')
print('Delivery', format(result_2, '.4f').rstrip('0') if 1e-10 < abs(result_3) < 0.1 else format(result_2, '.1f'), 'm³/d')
print('Quantity margin', format(result_3, '.4f').rstrip('0') if 1e-10 < abs(result_3) < 0.1 else format(result_3, '.1f'), 'm³/d')
print('Break-even recovery', format(result_4, '.2f'), '%')
