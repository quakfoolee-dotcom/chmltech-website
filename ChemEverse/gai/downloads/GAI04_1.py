# GAI04_1 · Normalize two scores
from math import sqrt, exp, floor, log

a = 1  # Logit A (–), range -3 to 3
b = 1  # Logit B (–), range -3 to 3
c = 1  # Temperature (–), range 0.5 to 3
if type(a) not in (int, float) or not -3 <= a <= 3:
    raise ValueError('Check a type and range')
position = (a - (-3)) / 0.5
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.5 for a')
if type(b) not in (int, float) or not -3 <= b <= 3:
    raise ValueError('Check b type and range')
position = (b - (-3)) / 0.5
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.5 for b')
if type(c) not in (int, float) or not 0.5 <= c <= 3:
    raise ValueError('Check c type and range')
position = (c - (0.5)) / 0.25
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 0.25 for c')

result_1 = (100 / (1 + exp(((b - a) / c))))  # Probability A
result_2 = (100 / (1 + exp(((a - b) / c))))  # Probability B
result_3 = (100 / ((1 + exp(((b - a) / c))) ** 5))  # All five choose A
print('Probability A', format(result_1, '.2e') if 0 < result_1 < 0.01 else ('>99.99' if 99.99 < result_1 < 100 else format(result_1, '.2f')), '%')
print('Probability B', format(result_2, '.2e') if 0 < result_2 < 0.01 else ('>99.99' if 99.99 < result_2 < 100 else format(result_2, '.2f')), '%')
print('All five choose A', format(result_3, '.2e') if 0 < result_3 < 0.01 else ('>99.99' if 99.99 < result_3 < 100 else format(result_3, '.3f')), '%')
