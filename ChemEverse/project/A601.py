"""A-601 educational calculations. Python 3, standard library only."""
from math import pi, isclose
def water(feed=1000, recovery=.75):
    assert feed > 0 and 0 <= recovery <= 1
    gross=feed*1.07
    cake=feed*.01
    ro=gross-feed*(.04+.01+.03)
    product=ro*recovery
    concentrate=ro-product
    assert isclose(product+concentrate+cake, feed)
    return dict(feed=feed, gross=gross, product=product, concentrate=concentrate, wet_cake=cake)
print(water())
print(water(recovery=.70))
a, b = 742.5, 700
value = a-b
assert isclose(value, 42.5, abs_tol=1e-8)
print("Net reuse margin",round(value, 4),"m³/d")
a, b = 742.5, 1000
value = 100*a/b
assert isclose(value, 74.25, abs_tol=1e-8)
print("Overall recovery",round(value, 4),"%")
a, b = 742.5, 350
value = a*b
assert isclose(value, 259875, abs_tol=1e-8)
print("Annual production",round(value, 4),"m³/year")
a, b = 10, 30
value = a+b
assert isclose(value, 40, abs_tol=1e-8)
print("Wash return",round(value, 4),"m³/d")
a, b = 40, 30
value = a+b
assert isclose(value, 70, abs_tol=1e-8)
print("Total return",round(value, 4),"m³/d")
a, b = 1000, 70
value = a+b
assert isclose(value, 1070, abs_tol=1e-8)
print("Equalization inflow",round(value, 4),"m³/d")
a, b = 1070, 40
value = a-b
assert isclose(value, 1030, abs_tol=1e-8)
print("Clarifier overflow",round(value, 4),"m³/d")
a, b = 30, 40
value = 100*a/b
assert isclose(value, 75, abs_tol=1e-8)
print("Press liquid yield",round(value, 4),"%")
a, b = 1030, 10
value = a-b
assert isclose(value, 1020, abs_tol=1e-8)
print("Media discharge",round(value, 4),"m³/d")
a, b = 30, 6
value = a/b
assert isclose(value, 5, abs_tol=1e-8)
print("Process sheet average",round(value, 4),"items/sheet")
a, b = 18, 14
value = a-b
assert isclose(value, 4, abs_tol=1e-8)
print("Unverified continuations",round(value, 4),"links")
a, b = 16, 20
value = 100*a/b
assert isclose(value, 80, abs_tol=1e-8)
print("Record coverage",round(value, 4),"%")
a, b = 1070, 24
value = a/b
assert isclose(value, 44.583333333333336, abs_tol=1e-8)
print("Transfer duty",round(value, 4),"m³/h")
a, b = 1070, 1.2
value = a*b/24
assert isclose(value, 53.5, abs_tol=1e-8)
print("Pump rating",round(value, 4),"m³/h")
a, b = 44.583, 53.5
value = 100*a/b
assert isclose(value, 83.33271028037383, abs_tol=1e-8)
print("Duty vs rating",round(value, 4),"%")
a, b = 1070, 4
value = a*b/24
assert isclose(value, 178.33333333333334, abs_tol=1e-8)
print("Equalization storage",round(value, 4),"m³")
a, b = 742.5, 8
value = a*b/24
assert isclose(value, 247.5, abs_tol=1e-8)
print("Product storage",round(value, 4),"m³")
a, b = 247.5, 3
value = a/b
assert isclose(value, 82.5, abs_tol=1e-8)
print("Tank plan area",round(value, 4),"m²")
a, b = 250, 20
value = a*b/3600
assert isclose(value, 1.3888888888888888, abs_tol=1e-8)
print("Hydraulic power",round(value, 4),"kW")
a, b = 1.389, 0.75
value = a/b
assert isclose(value, 1.852, abs_tol=1e-8)
print("Shaft power",round(value, 4),"kW")
a, b = 4, 15
value = 4.18*a*b
assert isclose(value, 250.79999999999998, abs_tol=1e-8)
print("Exchanger load",round(value, 4),"kW")
a, b = 41.25, 102
value = 4*a/3600/(pi*(b/1000)**2)
assert isclose(value, 1.4022686578966816, abs_tol=1e-8)
print("RO feed velocity",round(value, 4),"m/s")
a, b = 0.008171, 48
value = a*b
assert isclose(value, 0.392208, abs_tol=1e-8)
print("Illustrative run volume",round(value, 4),"m³")
a, b = 48, 1.402
value = a/b
assert isclose(value, 34.236804564907274, abs_tol=1e-8)
print("Pipe transit",round(value, 4),"s")
a, b = 4, 1.5
value = a*b**2/2
assert isclose(value, 4.5, abs_tol=1e-8)
print("Local loss",round(value, 4),"kPa")
a, b = 2.5, 1.3
value = a+b
assert isclose(value, 3.8, abs_tol=1e-8)
print("Combined coefficient",round(value, 4),"dimensionless")
a, b = 4.5, 12
value = a+b
assert isclose(value, 16.5, abs_tol=1e-8)
print("Series losses",round(value, 4),"kPa")
a, b = 20, 40
value = (a/b)**2
assert isclose(value, 0.25, abs_tol=1e-8)
print("Valve differential",round(value, 4),"bar")
a, b = 20, 25
value = (a/b)**2
assert isclose(value, 0.6400000000000001, abs_tol=1e-8)
print("Reduced opening case",round(value, 4),"bar")
a, b = 58, 54
value = a-b
assert isclose(value, 4, abs_tol=1e-8)
print("Travel error",round(value, 4),"points")
a, b = 37.5, 75
value = 4+16*a/b
assert isclose(value, 12, abs_tol=1e-8)
print("Transmitter output",round(value, 4),"mA")
a, b = 16, 75
value = (a-4)*b/16
assert isclose(value, 56.25, abs_tol=1e-8)
print("Indicated flow",round(value, 4),"m³/h")
a, b = 41.25, 75
value = 100*a/b
assert isclose(value, 55, abs_tol=1e-8)
print("Span utilisation",round(value, 4),"%")
a, b = 12, 50
value = (a-4)*b/16
assert isclose(value, 25, abs_tol=1e-8)
print("Temperature indication",round(value, 4),"°C")
a, b = 12, 75
value = (a-4)*b/16
assert isclose(value, 37.5, abs_tol=1e-8)
print("Flow comparison",round(value, 4),"m³/h")
a, b = 25, 24.6
value = a-b
assert isclose(value, 0.3999999999999986, abs_tol=1e-8)
print("Channel offset",round(value, 4),"K")
a, b = 42.92, 41
value = a-b
assert isclose(value, 1.9200000000000017, abs_tol=1e-8)
print("Flow error",round(value, 4),"m³/h")
a, b = 1.92, 2
value = a*b
assert isclose(value, 3.84, abs_tol=1e-8)
print("Inventory gain",round(value, 4),"m³")
a, b = 230, 101
value = a+b
assert isclose(value, 331, abs_tol=1e-8)
print("Pressure reference",round(value, 4),"kPa abs")
a, b = 30, 0.4
value = a*b
assert isclose(value, 12, abs_tol=1e-8)
print("Follower target",round(value, 4),"m³/h")
a, b = 2, 3
value = a*b
assert isclose(value, 6, abs_tol=1e-8)
print("Proportional increment",round(value, 4),"points")
a, b = 72, 50
value = a-b
assert isclose(value, 22, abs_tol=1e-8)
print("Second range demand",round(value, 4),"points above split")
a, b = 96, 91
value = a-b
assert isclose(value, 5, abs_tol=1e-8)
print("Invalid intervals",round(value, 4),"intervals")
a, b = 5, 15
value = a*b
assert isclose(value, 75, abs_tol=1e-8)
print("Lost duration",round(value, 4),"min")
a, b = 91, 96
value = 100*a/b
assert isclose(value, 94.79166666666667, abs_tol=1e-8)
print("Availability",round(value, 4),"%")
a, b = 12, 9
value = a-b
assert isclose(value, 3, abs_tol=1e-8)
print("Pressure record gap",round(value, 4),"records")
a, b = 1200, 101
value = a+b
assert isclose(value, 1301, abs_tol=1e-8)
print("Converted gauge reading",round(value, 4),"kPa abs")
a, b = 12, 0.75
value = a*b
assert isclose(value, 9, abs_tol=1e-8)
print("Document review effort",round(value, 4),"h")
a, b = 990, 75
value = a*b/100
assert isclose(value, 742.5, abs_tol=1e-8)
print("Membrane product",round(value, 4),"m³/d")
a, b = 990, 742.5
value = a-b
assert isclose(value, 247.5, abs_tol=1e-8)
print("Concentrate",round(value, 4),"m³/d")
a, b = 11.574074, 20
value = 4.18*a*b
assert isclose(value, 967.5925863999998, abs_tol=1e-8)
print("Sensible heat rate",round(value, 4),"kW")
a, b = 990, 50
value = 1000*a/24/b
assert isclose(value, 825, abs_tol=1e-8)
print("Net UF area",round(value, 4),"m²")
a, b = 742.5, 18
value = 1000*a/24/b
assert isclose(value, 1718.75, abs_tol=1e-8)
print("Net RO area",round(value, 4),"m²")
a, b = 1070, 1.25
value = a*b/24
assert isclose(value, 55.729166666666664, abs_tol=1e-8)
print("Clarifier area",round(value, 4),"m²")
a, b = 73, 66
value = a-b
assert isclose(value, 7, abs_tol=1e-8)
print("Repeated line IDs",round(value, 4),"rows")
a, b = 48, 6
value = a/b
assert isclose(value, 8, abs_tol=1e-8)
print("Mean instrument density",round(value, 4),"functions/sheet")
a, b = 81, 84
value = 100*a/b
assert isclose(value, 96.42857142857143, abs_tol=1e-8)
print("Valve record match",round(value, 4),"%")
a, b = 6, 12
value = a*b
assert isclose(value, 72, abs_tol=1e-8)
print("Coincident air",round(value, 4),"NL/min")
a, b = 6, 2
value = a*b
assert isclose(value, 12, abs_tol=1e-8)
print("Rinse campaign",round(value, 4),"m³")
a, b = 1000, 1.1
value = a*b
assert isclose(value, 1100, abs_tol=1e-8)
print("Daily electricity",round(value, 4),"kWh/d")
a, b = 247.5, 30.9375
value = a/b
assert isclose(value, 8, abs_tol=1e-8)
print("Transfer duration",round(value, 4),"h")
a, b = 2, 3
value = a*b
assert isclose(value, 6, abs_tol=1e-8)
print("Storage rise",round(value, 4),"m³")
a, b = 742.5, 6
value = a-b
assert isclose(value, 736.5, abs_tol=1e-8)
print("True use during filling",round(value, 4),"m³")
a, b = 25, 18
value = a-b
assert isclose(value, 7, abs_tol=1e-8)
print("Open after first review",round(value, 4),"comments")
a, b = 7, 25
value = 100*a/b
assert isclose(value, 28, abs_tol=1e-8)
print("Recheck fraction",round(value, 4),"%")
a, b = 25, 25
value = a-b
assert isclose(value, 0, abs_tol=1e-8)
print("Final residual",round(value, 4),"comments")
a, b = 6, 3
value = a*b
assert isclose(value, 18, abs_tol=1e-8)
print("Discipline hours",round(value, 4),"person-hours")
a, b = 32, 28
value = a-b
assert isclose(value, 4, abs_tol=1e-8)
print("Evidence gap",round(value, 4),"files")
a, b = 28, 32
value = 100*a/b
assert isclose(value, 87.5, abs_tol=1e-8)
print("Evidence coverage",round(value, 4),"%")
a, b = 990, 75
value = a*b/100
assert isclose(value, 742.5, abs_tol=1e-8)
print("Net delivery",round(value, 4),"m³/d")
a, b = 990, 70
value = a*b/100
assert isclose(value, 693, abs_tol=1e-8)
print("Sensitivity at lower recovery",round(value, 4),"m³/d")
a, b = 399662.5, 259875
value = a/b
assert isclose(value, 1.5379028379028379, abs_tol=1e-8)
print("Annual unit cost",round(value, 4),"CAD/m³")