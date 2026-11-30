"""Check that calc() in assets/js/cfd6.js gives the same numbers as calc() in model.py (random inputs)."""
import json, os, random, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import model
js = open(os.path.join(HERE, "..", "..", "..", "assets", "js", "cfd6.js")).read()
fn = re.search(r"  function calc\(p\) \{.*?\n  \}\n", js, re.S).group(0)
random.seed(1); cases = []
for _ in range(2000):
    # every input varied: each default scaled by a random factor, plus the per-study overrides
    p = {k: (v * random.uniform(0, 3) if isinstance(v, float) else v) for k, v in model.DEFAULTS.items()}
    p.update(n=random.randint(0, 40), cx=random.choice(list(model.CX)))
    for k, hi in (("hours", 400), ("core", 30000), ("consult", 50000), ("test", 150000)):
        if random.random() < .5: p[k] = random.uniform(0, hi)
    cases.append(p)
prog = f"var CX={json.dumps(model.CX)},YEARS={model.YEARS};{fn};var C={json.dumps(cases)};console.log(JSON.stringify(C.map(calc)));"
out = json.loads(subprocess.run(["node"], input=prog, capture_output=True, text=True, check=True).stdout)
bad = 0
for p, j in zip(cases, out):
    py = model.calc(p)
    for k in py:
        for f in ("fixed", "var", "total"):
            if abs(py[k][f] - j[k][f]) > 1e-6 * max(1, abs(py[k][f])): bad += 1
print(f"{len(cases)} random cases, {bad} mismatches"); sys.exit(1 if bad else 0)
