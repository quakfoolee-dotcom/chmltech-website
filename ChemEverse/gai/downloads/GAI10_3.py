# GAI10_3 · Ambiguous character
from math import sqrt, exp, floor, log

a = 32  # Window length (tokens), range 16 to 80
b = 8  # Overlap (tokens), range 0 to 15
c = 49  # First required token (position), range 1 to 160
d = 10  # Required span (tokens), range 2 to 24
if type(a) not in (int, float) or not 16 <= a <= 80:
    raise ValueError('Check a type and range')
position = (a - (16)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for a')
if type(b) not in (int, float) or not 0 <= b <= 15:
    raise ValueError('Check b type and range')
position = (b - (0)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for b')
if type(c) not in (int, float) or not 1 <= c <= 160:
    raise ValueError('Check c type and range')
position = (c - (1)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for c')
if type(d) not in (int, float) or not 2 <= d <= 24:
    raise ValueError('Check d type and range')
position = (d - (2)) / 1
if abs(position - round(position)) > 1e-6:
    raise ValueError('Use step 1 for d')

result_1 = (1 + ((a - b) * floor(((c - 1) / (a - b)))))  # Window start
result_2 = (((1 + ((a - b) * floor(((c - 1) / (a - b))))) + a) - c)  # Remaining capacity
result_3 = (1 if (((1 + ((a - b) * floor(((c - 1) / (a - b))))) + a) - c) >= d else 0)  # Span captured
result_4 = (a / (a - b))  # Long-run text multiplier
print('Window start', format(result_1, '.0f'), 'position')
print('Remaining capacity', format(result_2, '.0f'), 'tokens')
print('Span captured', format(result_3, '.0f'), 'flag')
print('Long-run text multiplier', format(result_4, '.2f'), 'ratio')
