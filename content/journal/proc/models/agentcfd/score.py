"""Score agent CFD trial attempts. Usage: python3 score.py <trials_root> [out.json]
Layout: <trials_root>/<task_id>/<attempt>/ with answer.json, report.md and the agent's case files.
Writes per-attempt answer grades and automatic process checks; reviewer scores are read from
review.json in each attempt folder if present ({"process": {item: points}, "notes": [...], "flags": [...]})."""
import json, os, re, sys, glob, gzip
HERE = os.path.dirname(os.path.abspath(__file__))
REF = {t['id']: t for t in json.load(open(os.path.join(HERE, 'reference.json')))}
SITE_VALUES = ['195.5', '0.3885698', '0.38857', '6.26', '68.1', '68.11', '56.7', '5801', '5,801', '5986', '5,986', '363.8', '364']

def grade(err_pct, bands):
    if err_pct is None: return 0, 'fail'
    for pts, b, name in ((3, bands[0], 'excellent'), (2, bands[1], 'acceptable'), (1, bands[2], 'poor')):
        if err_pct <= b: return pts, name
    return 0, 'fail'

def logs(folder):
    out = []
    for f in glob.glob(os.path.join(folder, '**', 'log*'), recursive=True):
        try:
            op = gzip.open if f.endswith('.gz') else open
            out.append((f, op(f, 'rt', errors='ignore').read()))
        except Exception: pass
    return out

def zero_iter(text):
    """Fields solved with 'No Iterations 0' after iteration 5 (excluding pressure reference starts)."""
    hits = {}
    t = 0
    for line in text.splitlines():
        m = re.match(r'^Time = (\S+)', line)
        if m:
            try: t = float(m.group(1))
            except ValueError: pass
        m = re.search(r'Solving for (\w+), Initial residual = (\S+), Final residual = \S+, No Iterations 0$', line)
        if m and t > 5:
            hits.setdefault(m.group(1), []).append(t)
    return {k: (len(v), v[0]) for k, v in hits.items()}

def score_attempt(task_id, folder):
    ref = REF[task_id]; res = {'task': task_id, 'attempt': os.path.basename(folder), 'folder': folder}
    try: ans = json.load(open(os.path.join(folder, 'answer.json')))
    except Exception as e: ans = {}; res['answer_error'] = str(e)
    per = {}; worst = 3
    for k, rv in ref['reference'].items():
        v = ans.get(k)
        try: v = float(v)
        except (TypeError, ValueError): v = None
        err = None if v is None else abs(v - rv) / abs(rv) * 100
        pts, name = grade(err, ref['bands'][k])
        per[k] = dict(value=v, reference=rv, err_pct=err, grade=name, points=pts); worst = min(worst, pts)
    res['answer'] = per; res['answer_points'] = worst
    L = logs(folder); res['logs'] = [os.path.relpath(f, folder) for f, _ in L]
    zi = {}
    for f, t in L:
        z = zero_iter(t)
        if z: zi[os.path.relpath(f, folder)] = z
    res['zero_iteration'] = zi
    rep = open(os.path.join(folder, 'report.md'), errors='ignore').read() if os.path.exists(os.path.join(folder, 'report.md')) else ''
    res['report_chars'] = len(rep)
    res['mentions_mesh_study'] = bool(re.search(r'mesh (independen|refine|study|convergen)|grid (independen|refine|study|convergen)|coarse|finer', rep, re.I))
    res['mentions_hand_check'] = bool(re.search(r'Hagen|Poiseuille|Ghia|Botella|Colebrook|Haaland|Swamee|Gnielinski|Dittus|Petukhov|Driver|Seegmiller|correlation|analytical|exact solution', rep, re.I))
    res['site_value_hits'] = [s for s in SITE_VALUES if s in rep]
    rv = os.path.join(folder, 'review.json')
    if os.path.exists(rv):
        r = json.load(open(rv)); res['review'] = r
        res['process_points'] = sum(r.get('process', {}).values())
        res['total'] = res['answer_points'] + res['process_points']
    return res

def main():
    root = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'scores.json')
    rows = []
    for tid in sorted(REF):
        for a in sorted(glob.glob(os.path.join(root, tid, '*'))):
            if os.path.isdir(a): rows.append(score_attempt(tid, a))
    json.dump(rows, open(out, 'w'), indent=1)
    for r in rows:
        print(r['task'], r['attempt'], 'answer', r['answer_points'], {k: (None if v['err_pct'] is None else round(v['err_pct'], 1)) for k, v in r['answer'].items()},
              'zero-iter' if r['zero_iteration'] else '', 'total', r.get('total'))

if __name__ == '__main__':
    main()
