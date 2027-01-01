# GAI07_3 · Use the site denominator
from math import sqrt, exp, floor, log

a = 3  # Boundary (code), range 1 to 3
b = 75  # RO recovery (%), range 60 to 90
c = 247.5  # RO reject reading (m³/d), range 0 to 450
d = 70  # Internal returns (m³/d), range 0 to 120
if type(a) not in (int, float) or not 1 <= a <= 3:
    raise ValueError('Check a type and range')
position = (a - (1)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 60 <= b <= 90:
    raise ValueError('Check b type and range')
position = (b - (60)) / 0.5
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.5 for b')
if type(c) not in (int, float) or not 0 <= c <= 450:
    raise ValueError('Check c type and range')
position = (c - (0)) / 0.5
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.5 for c')
if type(d) not in (int, float) or not 0 <= d <= 120:
    raise ValueError('Check d type and range')
position = (d - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for d')

result_1 = ((1000 + d) if a == 1 else (990 if a == 2 else 1000))  # Boundary inlet
result_2 = (((1000 + d) - 1070) if a == 1 else ((990 - ((990 * b) / 100)) - c))  # Boundary residual
result_3 = ((990 * b) / ((1000 + d) if a == 1 else (990 if a == 2 else 1000)))  # Product / inlet
result_4 = (((990 * b) / 100) - 700)  # Delivery margin
print('Boundary inlet', format(result_1, '.0f'), 'm³/d')
print('Boundary residual', format(result_2, '.2f'), 'm³/d')
print('Product / inlet', format(result_3, '.2f'), '%')
print('Delivery margin', format(result_4, '.2f'), 'm³/d')
