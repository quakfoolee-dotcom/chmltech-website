"""ICV07 extension. Reconstruct a mask from raw camera values, using only Python 3."""
import csv
from pathlib import Path

W, H = 120, 80

def neighbours(j):
    """Four neighbours, with no wrap from one row to the next."""
    x, y = j % W, j // W
    if x: yield j-1
    if x < W-1: yield j+1
    if y: yield j-W
    if y < H-1: yield j+W

def components(mask):
    remaining = set(mask)
    sizes = []
    while remaining:
        stack = [remaining.pop()]
        area = 0
        while stack:
            j = stack.pop()
            area += 1
            for k in neighbours(j):
                if k in remaining:
                    remaining.remove(k)
                    stack.append(k)
        sizes.append(area)
    return sorted(sizes, reverse=True)

def smooth(raw):
    """Take the mean over the available part of a 3 by 3 square and round once."""
    for j in range(W*H):
        x, y = j % W, j // W
        patch = [raw[v*W+u] for v in range(max(y-1,0),min(y+2,H))
                 for u in range(max(x-1,0),min(x+2,W))]
        yield round(sum(patch)/len(patch))

for case, cut in [('reference',125),('challenge',150)]:
    p = Path(__file__).resolve().parents[1]/'frames'/('ICV07_'+case+'.csv')
    with p.open() as file:
        rows = list(csv.DictReader(file))
    assert len(rows)==W*H and all((int(r['x']),int(r['y']))==(j%W,j//W) for j,r in enumerate(rows))
    truth = {j for j,r in enumerate(rows) if int(r['reference'])}
    smoothed = list(smooth([int(r['raw']) for r in rows]))
    assert smoothed == [int(r['filtered']) for r in rows]
    print(case, '  cut/DN  objects   Dice   added   missed   largest area/px²')
    for t in sorted({70,90,105,125,150,185,cut}):
        pred = {j for j,g in enumerate(smoothed) if g<=t}
        if t==cut:
            assert pred == {j for j,r in enumerate(rows) if int(r['mask'])}
        areas = components(pred)
        dice = 2*len(pred & truth)/(len(pred)+len(truth))
        print(f"{'*' if t==cut else ' ':10s}{t:6d}{len(areas):9d}{dice:9.4f}{len(pred-truth):8d}{len(truth-pred):9d}{max(areas,default=0):14d}")
print('* marks the browser preset. Explain why a high overlap can coexist with a count error.')
