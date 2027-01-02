"""Recalculate the 20 ICV plant plots. The three columns use the order shown in the lesson.
Open the matching CSV for input values, units and scenario labels. Python 3.10+.
"""
from pathlib import Path
import csv
from math import pi, exp, sqrt, isclose, floor

ROOT = Path(__file__).resolve().parents[1]/'plots'

def values(lesson, x):
    """x is in the units on the horizontal axis. Each return value uses the vertical axis units."""
    if lesson == 1:
        return [x, .7*x, .4*x]
    if lesson == 2:
        radians_per_bar = (270/10)*pi/180
        return [(error/x)/radians_per_bar for error in (1,2,5)]
    if lesson == 3:
        folded = [x - floor(x/f)*f for f in (20,30,120)]
        return [min(r, f-r) for r,f in zip(folded,(20,30,120))]
    if lesson == 4:
        return [800*(x+(1-x)*(scene/800)**4)**.25 for scene in (600,800,1000)]
    if lesson == 5:
        relative_concentration = exp(-x/20)
        return [min(1,g*relative_concentration) for g in (1,2,4)]
    if lesson == 6:
        # The area under a Gaussian absorption dip stays fixed as width increases.
        result=[]
        for blur in (0,5,15):
            variance = 25 + blur**2
            depth = 2/sqrt(variance)
            result.append(.70-depth*exp(-(x-960)**2/(2*variance)))
        return result
    if lesson == 7:
        return [change - change*exp(-x) for change in (-10,0,10)]
    if lesson == 8:
        return [x,max(x-2,0),max(x-4,0)]
    if lesson == 9:
        # A missing value beyond the particle edge is different from a tangent.
        return [sqrt((2*r)**2-4*x*x) if x<=r else None for r in (40,45,50)]
    if lesson == 10:
        starts = (20,27.5,35)
        return [max(0,min(.4*(x-low),.4*(low+40-x))) for low in starts]
    if lesson == 11:
        return [10+x*v for v in (20,60,100)]
    if lesson == 12:
        return [100*exp(-x/decay_length) for decay_length in (10,20,40)]
    if lesson == 13:
        return [100-100*holdout**(x-1) for holdout in (.8,.5,.2)]
    if lesson == 14:
        return [x/15,x/7.5,x/5]
    if lesson == 15:
        intersection = (60-x)*30
        overlap = intersection/(3600-intersection)
        return [overlap-threshold for threshold in (.3,.5,.7)]
    if lesson == 16:
        return [100*(sqrt((2*area+x)/area)-1) for area in (16,32,64)]
    if lesson == 17:
        return [10-x/10,0,x/10-10]
    if lesson == 18:
        confirmed = 90*x
        return [100*confirmed/(confirmed+(100-x)*false) for false in (.5,2,5)]
    if lesson == 19:
        ages = []
        for service in (35,50,65):
            free = 0
            for n in range(int(x)):
                capture = n*50
                free = max(capture,free)+service
            ages.append(free+15-capture)
        return ages
    if lesson == 20:
        return [x+(100-x)*rejected/100 for rejected in (40,100,160)]

if __name__ == '__main__':
    points = absent = 0
    for i in range(1,21):
        with (ROOT/f'ICV{i:02}.csv').open(encoding='utf-8') as file:
            table = csv.reader(file)
            header = next(table)
            prev = float('-inf')
            for row in table:
                x = float(row[0])
                assert len(row)==4 and x>prev
                prev = x
                for y,ref in zip(row[1:],values(i,x)):
                    if ref is None:
                        assert y == ''
                        absent += 1
                    else:
                        assert isclose(float(y),ref,abs_tol=1e-9,rel_tol=1e-10), (i,x,y,ref)
                        points += 1
            print(f'ICV{i:02}   {header[0]}   OK')
    print(points, 'numeric values checked and', absent, 'non-intersections verified')
