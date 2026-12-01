"""Resumable batch runner for the surrogate dataset: one worker runs the listed cases in order, skipping any case that
already has cases/<id>/result.json or that another worker has claimed (cases/<id>.lock). Start two workers for the two
cores. After a server restart, delete stale *.lock files (no worker running) and start again: finished cases are kept,
and a case cut off mid-run restarts from its latest saved iteration.
Usage: python3 batch.py <id> [<id> ...]      or      python3 batch.py --all   (design.json order)"""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(HERE, "cases")


def order():
    d = json.load(open(os.path.join(HERE, "design.json")))
    rank = {"anchor": 0, "train": 1, "test": 2, "extrap": 3, "active": 4, "check": 5}
    cs = d["cases"]
    # first 16 Sobol points, then the test set, then the rest, so early results can already be tested
    first = [c["id"] for c in cs if c["set"] == "anchor"] + [c["id"] for c in cs if c["set"] == "train"][:16]
    test = [c["id"] for c in cs if c["set"] == "test"]
    rest = [c["id"] for c in sorted(cs, key=lambda c: rank[c["set"]]) if c["id"] not in first + test]
    return first + test + rest


def main(ids):
    os.makedirs(CASES, exist_ok=True)
    for cid in ids:
        if os.path.exists(os.path.join(CASES, cid, "result.json")): continue
        lock = os.path.join(CASES, cid + ".lock")
        try: os.mkdir(lock)
        except FileExistsError: continue
        t0 = time.time()
        with open(os.path.join(CASES, cid + ".out"), "a") as f:
            r = subprocess.run([sys.executable, os.path.join(HERE, "sim.py"), cid], stdout=f, stderr=subprocess.STDOUT, cwd=HERE)
        os.rmdir(lock)
        print(cid, "exit", r.returncode, round(time.time() - t0), "s", flush=True)


if __name__ == "__main__":
    main(order() if sys.argv[1:] == ["--all"] else sys.argv[1:])
