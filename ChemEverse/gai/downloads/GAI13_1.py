# GAI13_1 · Approved daily flow
from math import sqrt, exp, floor, log

a = 1  # Approved function (flag), range 0 to 1
b = 1  # Unit supplied (code), range 0 to 2
c = 990  # RO feed (unit from code b), range -1 to 1200
d = 0.75  # Recovery (fraction), range -1 to 1.5
if type(a) not in (int, float) or not 0 <= a <= 1:
    raise ValueError('Check a type and range')
position = (a - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 0 <= b <= 2:
    raise ValueError('Check b type and range')
position = (b - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for b')
if type(c) not in (int, float) or not -1 <= c <= 1200:
    raise ValueError('Check c type and range')
position = (c - (-1)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for c')
if type(d) not in (int, float) or not -1 <= d <= 1.5:
    raise ValueError('Check d type and range')
position = (d - (-1)) / 0.05
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.05 for d')

result_1 = (1 if (a == 1 and b == 1 and c >= 0 and d >= 0 and d <= 1) else 0)  # Calculator calls
result_2 = (1 if a == 0 else (2 if b != 1 else (3 if c < 0 else (4 if (d < 0 or d > 1) else 0))))  # Disposition
result_3 = ((c * d) if (a == 1 and b == 1 and c >= 0 and d >= 0 and d <= 1) else (-1))  # Delivery or −1 marker
print('Calculator calls', format(result_1, '.0f'), 'count')
print('Disposition', format(result_2, '.0f'), 'code')
print('Delivery or −1 marker', '-1' if result_3 == -1 else format(result_3, '.2f'), 'm³/d')
