"""TRS20. Pass training CSV first. Optionally append the validation CSV."""
import csv, sys, math
from statistics import mean
def read(path):
    with open(path,encoding='utf-8-sig') as f:
        r=csv.reader(f)
        next(r)
        return [(float(t),float(y)) for t,y in r]
def phi(t):
    return 2*(math.exp(-.05*t)-math.exp(-.1*t))
def score(rows):
    residuals=[A*phi(t)-y for t,y in rows]
    for (t,y),r in zip(rows,residuals):
        print(f"{t:4g} min   observed {y:7.3f}   predicted {y+r:7.3f}   error {r:+8.4f} K")
    print("RMSE, MAE, bias (K)",math.sqrt(mean(r*r for r in residuals)),mean(map(abs,residuals)),mean(residuals))
if __name__=='__main__':
    rows=read(sys.argv[1] if len(sys.argv)>1 else "TRS20_training.csv")
    A=sum(phi(t)*y for t,y in rows)/sum(phi(t)**2 for t,y in rows)
    print("Fitted A (K)",A,"Energy (kJ)",20*A,"peak rise (K)",.5*A)
    score(rows)
    if len(sys.argv)>2:
        held=read(sys.argv[2])
        for name,part in [('Validation',held),('Inside',[(t,y) for t,y in held if t<=20]),('Outside',[(t,y) for t,y in held if t>20])]:
            print(name)
            score(part)
