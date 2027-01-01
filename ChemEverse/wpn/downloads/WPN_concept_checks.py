"""Numerical checks for the 20 additional Concept problems.

Run with Python 3.9 or later. Use the units in each heading and change one
assumption at a time. The checks reproduce the examples for the stated inputs.
"""
from math import exp, log, log10, sqrt, isclose


def check(lesson, description, actual, expected, unit):
    """Compare calculations with the published precision."""
    if not isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-8):
        raise ValueError(f"WPN{lesson:02}: {description} gives {actual}, expected {expected}")
    print(f"WPN{lesson:02}  {description}: {actual:.6g} {unit}")


# 01. Salt leaves with liquid. Use kg/m³ for both concentrations.
minimum = (6 + 200 * 0.060) / (0.060 - 0.020)
check(1, "Minimum intake", minimum, 450, "m³/d")
check(1, "Unremoved salt", 400 * 0.020 + 6 - 200 * 0.060, 2, "kg/d")

# 02. Independent level readings add to the variance.
gap = 1020 - 790 - 200
sd = sqrt(10**2 + 20**2 + 10**2 + 5**2)
check(2, "Filling tank", (gap - 20) / sd, 0.4, "standard deviations")
check(2, "Emptying tank", (gap + 20) / sd, 2, "standard deviations")

# 03. Both makeup streams carry 10 g/m³.
flow_a, flow_b = 5000 / (50 - 10), 12000 / (150 - 30)
reuse = flow_b * (30 - 10) / (50 - 10)
check(3, "Freshwater", flow_a + flow_b - reuse, 175, "m³/d")
check(3, "Salt leaving", ((flow_a - reuse) * 50 + flow_b * 150) / 1000, 18.75, "kg/d")

# 04. Evaluate each upper endpoint separately.
bound = min(100 * 80 / (190 - 20), 100 * 60 / (150 - 10))
check(4, "Maximum return", round(bound, 2), 42.86, "m³/d")
check(4, "Sulfate at 43 m³/d", 10 + 0.43 * 140, 70.2, "mg/L")

# 05. Pay the annual connection charge in either year.
normal, disrupted = [days * 80 * 2 - 40000 for days in (300, 180)]
check(5, "Expected margin", 0.75 * normal + 0.25 * disrupted, 3200, "CAD/y")
check(5, "Break-even disruption probability", round(100 * normal / (normal - disrupted), 1), 41.7, "%")

# 06. Subtract the wash background before applying the dilution factor.
factor = sum((8 / 2)**j for j in range(4))
check(6, "Final solute", round(5 + (850 - 5) / factor, 2), 14.94, "mg/L")
check(6, "Maximum wash concentration", round((15 * factor - 850) / (factor - 1), 2), 5.06, "mg/L")

# 07. Carry the previous heel through successive complete cycles.
heel = 20
for cycle in range(1, 4):
    mixture = (40 * heel + 40 * 120) / 80
    heel = 120 + (mixture - 120) * exp(-20 * 6 / 80)
    check(7, f"Cycle {cycle} heel", round(heel, 2), [108.84, 118.76, 119.86][cycle-1], "mg/L")

# 08. Keep the original basin salt limit when diverting condensate.
diverted = 20
liquid = (80 - diverted) / 3
check(8, "Site freshwater", 4 * liquid + 24 + diverted, 124, "m³/d")
check(8, "Heat no longer returned to boiler", diverted * 4.18 * 60, 5016, "MJ/d")

# 09. Solve the mass-action equation by bisection on the physical interval.
lo, hi = 0, 12
for _ in range(60):
    x = (lo + hi) / 2
    if (12 - x) * (15 - x) > 100:
        lo = x
    else:
        hi = x
check(9, "Equilibrium precipitate", round(x, 3), 3.388, "mmol/kg water")

# 10. Apply collection losses after precipitation.
residual = 10 * (1 - 0.90 / 0.95)
check(10, "Threshold pH in the ideal model", round((18 - log10(residual)) / 2, 2), 9.14, "")
check(10, "Retained hydroxide", 100 * (10 - residual) * 0.95 * 0.08895, 80.055, "kg/d")

# 11. Integrate each hour of the linear breakthrough curve at its midpoint.
switch = int(0.75 * 16)
load = sum((5 - (j + 0.5) / 16) * 100 / 24 for j in range(switch))
check(11, "Charge captured", load, 231.25, "eq")
check(11, "Regeneration waste", 24 / switch * 3, 6, "m³/d")

# 12. Charge for all captured solids, including material that fails inspection.
def contribution(capture):
    qualified = 0.9 * capture * 2 / 3
    used = min(300, qualified)
    sold = min(200, qualified - used)
    return 0.60 * used + 0.25 * sold - 0.08 * capture - 0.12 * (1000 - used - sold)


best = (300 + 200) / 0.6
check(12, "Contribution at the demand limit", round(contribution(best), 2), 103.33, "CAD/d")
check(12, "Additional contribution", round(contribution(best) - contribution(900), 2), 5.33, "CAD/d")

# 13. Back-substitute the limiting flux into the film law.
tail = (6 - 0.83 * 0.06) / (1 - 0.83)
flux = 75 * log((40 - 0.06) / (tail - 0.06))
check(13, "Limiting flux", round(flux, 2), 10.03, "L/(m²·h)")
check(13, "Wall concentration", 0.06 + (tail - 0.06) * exp(flux / 75), 40, "g/L")

# 14. Weight the two prices by hours only for constant thermal duty.
fraction = (0.020 - (1.60 - 1.2 * 0.25) / 180) / (0.020 - 0.004)
check(14, "Low-cost heat window", round(24 * fraction, 1), 19.2, "h/d")
check(14, "Energy cost with 20 hours", 180 * (20 * 0.004 + 4 * 0.020) / 24 + 1.2 * 0.25, 1.50, "CAD/m³")

# 15. Compare two lifts at fixed evaporation duty.
duty = 3000 * 2300 / 3600
areas = [duty / (1.5 * (lift - 4)) for lift in (10, 12)]
powers = [duty * lift / (0.5 * (350 + lift)) for lift in (10, 12)]
extra = (powers[1] - powers[0]) * 8000 * 0.10
check(15, "Annual power cost increase", round(extra), 16472, "CAD/y")
check(15, "Break-even area cost", round(extra / (areas[0] - areas[1])), 309, "CAD/(m²·y)")

# 16. Enforce both grade and chemistry limits.
for retained, expected in [(0.10, 0.30), (0.20, 0.20), (0.30, 0.30)]:
    ceiling = min(30, 2000 * 0.003 / retained)
    check(16, f"Purge at {retained} m³/d carryover", max(0, 12 / ceiling - retained), expected, "m³/d")

# 17. Test the bypass where both streams meet the wash header.
treated = (200 * 80 - 80 * 100) / (200 - 50)
check(17, "Wash concentration", (treated * 50 + (80 - treated) * 200) / 100, 80, "mg/L")
check(17, "Cost before adding bypass hardware", round(20 * 3 + 0.5 * treated + 50, 2), 136.67, "CAD/d")

# 18. The level falls until discharge and inflow match again.
end = 2 + (8 - 2) * (80 / 160)**(8 / (16 - 8))
check(18, "Concentration after drawdown", end, 5, "kg/m³")
check(18, "Time until next quality limit", 80 * (8 - end) / (14 - 8) / 8, 5, "h")

# 19. Include the full annual payment regardless of downtime.
payment = 2000000 * 0.08 / (1 - 1.08**(-15))
check(19, "Break-even time", round(payment / (200 * (7 - 1.5 - 1)), 2), 259.62, "d/y")
check(19, "Shortfall at lower saving", round(payment - 330 * 200 * (6 - 1.5 - 1)), 2659, "CAD/y")

# 20. Sum repeated passes through the terminal train.
gross = sum(200 * (0.9 * 0.10)**n for n in range(40))
check(20, "Total flow through terminal train", round(gross, 2), 219.78, "m³/d")
check(20, "Freshwater", round(1000 - 600 - gross * 0.9 * 0.90, 2), 221.98, "m³/d")
check(20, "Backlog at 12% rejection", 200 - 220 * (1 - 0.12 * 0.9), 3.76, "m³/d")
