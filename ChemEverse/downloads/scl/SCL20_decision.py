"""Synthetic, ideal retained-solids check. All times in hours."""
for litres in (5,100,2000,20000):
 solids=litres*0.06
 concentrate=solids/0.20
 wet=solids/0.95
 permeate=litres-concentrate
 evaporated=concentrate-wet
 assert abs(litres-(wet+evaporated+permeate)) < 1e-8
 print(litres,'L, kg of solids, permeate, evaporation, wet powder:',solids,permeate,evaporated,wet)
for flux in [20,30]:
 for parallel,shared in [(1,False),(2,False),(2,True)]:
  filtration=permeate/parallel/(flux*100/parallel)
  drying=evaporated/(300 if shared else 600)
  print(flux,parallel,shared,'cycle hours',2+filtration+drying)
print('Net threshold',permeate/(100*(16-2-evaporated/600)))
