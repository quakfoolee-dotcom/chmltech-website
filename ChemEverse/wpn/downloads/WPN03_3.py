# WPN03 · Water pinch and minimum freshwater
# Synthetic example 3
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

ma = 10  # Washer A load (kg/d)
mb = 12  # Washer B load (kg/d)
cap = 30  # B inlet ceiling (mg/L)

af = 1000*ma/50  # Fresh flow into A (m³/d)
bf = 1000*mb/(150-cap)  # B limiting profile flow (m³/d)
mid = ma+bf*(50-cap)/1000  # Load through 50 mg/L (kg/d)
pin = 1000*mid/50  # Flow bound at 50 (m³/d)
total = 1000*(ma+mb)/150  # Flow bound at 150 (m³/d)
target = max(pin,total)  # Minimum fresh intake (m³/d)
transfer = min(af,bf*cap/50)  # Transfer from A to B (m³/d)
feed = target-af+transfer  # Actual B flow (m³/d)
cin = 50*transfer/feed  # Actual B inlet concentration (mg/L)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Fresh flow into A (m³/d) = ' + display(af))
print('B limiting profile flow (m³/d) = ' + display(bf))
print('Load through 50 mg/L (kg/d) = ' + display(mid))
print('Flow bound at 50 (m³/d) = ' + display(pin))
print('Flow bound at 150 (m³/d) = ' + display(total))
print('Minimum fresh intake (m³/d) = ' + display(target))
print('Transfer from A to B (m³/d) = ' + display(transfer))
print('Actual B flow (m³/d) = ' + display(feed))
print('Actual B inlet concentration (mg/L) = ' + display(cin))
