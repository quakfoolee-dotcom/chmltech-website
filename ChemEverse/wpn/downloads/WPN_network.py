"""WPN04 and WPN17. Exact vertex enumeration for the small linear teaching models.
Python 3.9+, standard library. Flow in m³/d, assays in mg/L and cost in CAD/d.
Use a sparse mathematical programming solver for larger systems.
"""
from itertools import combinations, product
from math import isclose

def dot(a, x):
    return sum(c * y for c, y in zip(a, x))

def solve(rows):
    """Solve the active linear equations. Skip rank-deficient intersections."""
    m = [[float(c) for c in a] + [float(b)] for a, b in rows]
    for j in range(len(m)):
        k = max(range(j, len(m)), key=lambda k: abs(m[k][j]))
        if abs(m[k][j]) < 1e-10:
            return None
        m[j], m[k] = m[k], m[j]
        m[j] = [c / m[j][j] for c in m[j]]
        for i in range(len(m)):
            if i != j:
                m[i] = [a - m[i][j] * b for a,b in zip(m[i], m[j])]
    return tuple(0. if abs(row[-1]) < 1e-9 else row[-1] for row in m)

def minimize(cost, limits):
    """Only use on these bounded polytopes. Include non-negativity explicitly."""
    n = len(cost)
    rows = list(limits) + [([-int(i==j) for i in range(n)], 0) for j in range(n)]
    candidates = []
    for active in combinations(rows, n):
        x = solve(active)
        if x is None:
            continue
        violation = max([0.] + [dot(a,x)-b for a,b in rows])
        if violation <= 1e-7:
            candidates.append((dot(cost,x), x, violation))
    if not candidates:
        raise ValueError("No feasible vertex")
    return min(candidates)

def allocation(chlor=180, sulf=110, demand=100, supply=80, pipes=(1,1,1,1)):
    """Four decisions are R1 to wash, R1 to scrubber, R2 to wash, R2 to scrubber."""
    assert demand > 0 and supply >= 0 and len(pipes)==4 and min(chlor,sulf)>=0
    limits = [([1,1,0,0],supply), ([0,0,1,1],50)]
    for j,(flow,cl,so) in enumerate([(demand,100,70),(60,160,140)]):
        def row(a,b):
            return [0,a,0,b] if j else [a,0,b,0]
        # Eliminate freshwater by its flow balance. Account for the assay of makeup.
        limits.extend([(row(1,1),flow),
                       (row(chlor-20,40),(cl-20)*flow),
                       (row(sulf-10,150),(so-10)*flow)])
    for i,opened in enumerate(pipes):
        if not opened:
            limits.append(([int(j==i) for j in range(4)],0))
    cost,(a,b,c,d),violation = minimize([-1]*4,limits)
    fw,fs = demand-a-c,60-b-d
    for r,s,f,q,u,v in [(a,c,fw,demand,100,70),(b,d,fs,60,160,140)]:
        assert isclose(r+s+f,q,abs_tol=1e-8)
        assert r*chlor+s*60+f*20 <= q*u+1e-7
        assert r*sulf+s*160+f*10 <= q*v+1e-7
    assert isclose(fw+fs,demand+60+cost,abs_tol=1e-7)
    return fw+fs,(a,b,c,d),violation

def routing(demand=100,supply=80,raw=200,limit=80,remove=.75,price=3,charge=.5,fee=50):
    """Fixed charge by explicit branch enumeration. Fresh has zero tracer."""
    assert min(demand,supply,raw,limit,price,charge,fee)>=0 and 0<=remove<=1
    limits = [([1,1],min(demand,supply)),([raw,raw*(1-remove)],limit*demand)]
    answers = {}
    for route in ['raw','polished','joint']:
        mask = {'raw':[0,1], 'polished':[1,0], 'joint':[0,0]}[route]
        term,(r,t),error = minimize([-price,charge-price],limits+[(mask,0)])
        # The installed layout pays the fixed fee even if it stands idle.
        # The joint search can decline installation and retain the raw layout.
        fixed = fee if route == 'polished' or t > 1e-10 else 0
        answers[route] = (price*demand + term + fixed, (r,t), error)
    answers['joint'] = min(answers.values())
    return answers

if __name__ == '__main__':
    print('WPN04 · availability, fresh flow, routing vector, max positive row excess (row units)')
    for mask in product([0,1],repeat=4):
        f,x,v = allocation(pipes=mask)
        print(''.join(map(str,mask)), round(f,4), tuple(round(i,4) for i in x), f'{v:.2g}')
    print('Two-user fresh flow at sulfate 210 mg/L', round(allocation(sulf=210)[0],4))
    print('WPN17 · route, CAD/d, (raw, polished), max positive row excess')
    routes = routing()
    for choice,(cost,x,v) in routes.items():
        print(choice,round(cost,2),tuple(round(i,4) for i in x),f'{v:.2g}')
    assert isclose(routes['joint'][0],410/3)
    print('Optimal over enumerated branches. Gap against the best enumerated feasible vertex is zero.')
    print('Extra daily cost of the best exclusive layout',round(min(routes[k][0] for k in ('raw','polished'))-routes['joint'][0],2))
