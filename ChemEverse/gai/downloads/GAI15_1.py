# GAI15_1 · Map an hourly source
from math import sqrt, exp, floor, log
from decimal import Decimal, ROUND_HALF_UP
def roundXL(x, n):
    return float(Decimal(str(x)).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))

a = 990  # RO feed (m³/d), range 900 to 1100
b = 75  # Recovery (%), range 60 to 90
c = 742.5  # Stored product (m³/d), range 0 to 1000
d = 1  # Formula and units verified (0 no, 1 yes), range 0 to 1
if type(a) not in (int, float) or not 900 <= a <= 1100:
    raise ValueError('Check a type and range')
position = (a - (900)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 60 <= b <= 90:
    raise ValueError('Check b type and range')
position = (b - (60)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for b')
if type(c) not in (int, float) or not 0 <= c <= 1000:
    raise ValueError('Check c type and range')
position = (c - (0)) / 0.001
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.001 for c')
if type(d) not in (int, float) or not 0 <= d <= 1:
    raise ValueError('Check d type and range')
position = (d - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for d')

result_1 = ((a * b) / 100)  # Independent product
result_2 = abs((c - ((a * b) / 100)))  # Absolute discrepancy
result_3 = (1 if (roundXL(abs((c - ((a * b) / 100))), 6) <= 0.001 and d == 1) else 0)  # Checks passed
print('Independent product', format(result_1, '.2f'), 'm³/d')
print('Absolute discrepancy', format(result_2, '.3f'), 'm³/d')
print('Checks passed', format(result_3, '.0f'), '1 yes, 0 hold')
