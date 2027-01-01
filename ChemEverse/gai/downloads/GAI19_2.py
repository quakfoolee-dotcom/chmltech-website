# GAI19_2 · Escalate a basis conflict
from math import sqrt, exp, floor, log

a = 742.5  # Production (m³), range 550 to 850
b = 690  # Delivery (m³), range 550 to 850
c = 52.5  # Inventory change (m³), range -100 to 100
d = 2  # Review state (0 missing, 1 aligned, 2 conflict, 3 approval), range 0 to 3
if type(a) not in (int, float) or not 550 <= a <= 850:
    raise ValueError('Check a type and range')
position = (a - (550)) / 0.5
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.5 for a')
if type(b) not in (int, float) or not 550 <= b <= 850:
    raise ValueError('Check b type and range')
position = (b - (550)) / 0.5
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.5 for b')
if type(c) not in (int, float) or not -100 <= c <= 100:
    raise ValueError('Check c type and range')
position = (c - (-100)) / 0.5
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.5 for c')
if type(d) not in (int, float) or not 0 <= d <= 3:
    raise ValueError('Check d type and range')
position = (d - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for d')

result_1 = (a - b)  # Apparent gap
result_2 = ((a - b) - c)  # Trial residual
result_3 = d  # Review action
print('Apparent gap', format(result_1, '.1f'), 'm³')
print('Trial residual', format(result_2, '.1f'), 'm³')
print('Review action', format(result_3, '.0f'), '0 ask, 1 reconcile, 2 escalate, 3 decline')
