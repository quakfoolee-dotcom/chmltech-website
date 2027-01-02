# Count spatial positions
from math import sqrt, pi, exp, log
A = 65  # Input width (px)
B = 5  # Kernel width (px)
C = 2  # Stride (px)
if not all(x > 0 and x == int(x) for x in (A, B, C)):
    raise ValueError("Use positive whole numbers for width, kernel and stride.")
result = max(0, (A-B)//C + 1)
print(f"{result:,.0f} positions")

# Trace the receptive field
from math import sqrt, pi, exp, log
A = 2  # Pool width (px)
B = 2  # Pool stride (px)
C = 3  # Second kernel width (positions)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C)) or not (A>0 and B>0 and C>0 and A==int(A) and B==int(B) and C==int(C)):
    raise ValueError("Check input ranges, denominators and count units.")
result = A+(C-1)*B
print(f"{result:,.0f} px")

# Correct a missed positive
from math import sqrt, pi, exp, log
A = 0.2  # Initial weight (1)
B = 2  # Feature (1)
C = -0.4  # Bias (1)
D = 1  # Reference label (1)
E = 0.1  # Learning rate (1)
from math import isfinite
if not all(isfinite(x) for x in (A, B, C, D, E)) or not (D>=0 and D<=1 and E>=0 and D==int(D)):
    raise ValueError("Use label 0 or 1 and a nonnegative learning rate.")
z = A*B + C
q = exp(-abs(z))
p = (1 if z >= 0 else q) / (1+q)
result = A - E*(p-D)*B
print(f"{result:,.2f} ")

span, jump = 1, 1
for kernel, stride in [(3,1),(2,2),(3,1)]:
    span += (kernel-1)*jump
    jump *= stride
print("Span in µm", 2*span)
