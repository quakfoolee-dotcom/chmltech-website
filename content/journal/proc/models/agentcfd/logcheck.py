"""Run the appendix log checker (agentcfd_appendix.py) on the runs the paper discusses and write logcheck.json.

Needs the full attempt folders (the solver logs are not in the download; they are tens of megabytes each).
Usage: python3 -I logcheck.py [trials_root]"""
import io, json, os, re, sys, contextlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import agentcfd_appendix as A

ROOT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/agentcfd-trials"
RUNS = {   # label: logs in order, relative to the trials root
    "T5_a1_pipe_d12 (support run, deducted)": ["T5_halfpipe/a1/pipe_d12/log.simpleFoam"],
    "T5_a2_V2 (validation run, deducted)": ["T5_halfpipe/a2/runs/V2/log.simpleFoam.part1", "T5_halfpipe/a2/runs/V2/log.simpleFoam"],
    "T5_a2_M4 (answer run, finest mesh)": ["T5_halfpipe/a2/runs/M4/log.simpleFoam"],
}


BLOCK = 250


def mostly_skipped(paths, field, frac=0.95):
    """First iteration from which every later block of 250 iterations has the field skipped in at least frac of them."""
    t, sk = 0.0, {}
    for p in paths:
        for line in open(os.path.join(ROOT, p), errors="ignore"):
            m = A.TIME.match(line)
            if m:
                try: t = float(m.group(1))
                except ValueError: pass
                continue
            m = A.SOLVE.search(line)
            if m and m.group(1) == field and m.group(3) == "0": b = int((t - 1) // BLOCK); sk[b] = sk.get(b, 0) + 1
    if not sk: return None
    last = int((t - 1) // BLOCK)
    start = None
    for b in range(last, -1, -1):
        if sk.get(b, 0) >= frac * BLOCK: start = b
        elif b < last: break
    return None if start is None else start * BLOCK


def check(paths):
    rows, mon = A.read([os.path.join(ROOT, p) for p in paths], re.compile(A.DEFAULT))
    end = mon[-1][1]; out = {}
    for f, d in sorted(rows.items()):
        fs = d["first_skip"] if d["first_skip"] is not None and d["first_skip"] > 5 else None
        rel = None
        if fs is not None:
            v0 = A.value_at(mon, fs); rel = abs(end - v0) / abs(v0)
        ms = mostly_skipped(paths, f) if d["skips"] else None
        rel2 = None if ms is None else abs(end - A.value_at(mon, ms)) / abs(A.value_at(mon, ms))
        out[f] = dict(solves=d["solves"], skipped=d["skips"], first_skip=fs, change_after_first_skip=None if rel is None else round(rel, 5),
                      skipped_95pct_from=ms, change_after_95pct_skipped=None if rel2 is None else round(rel2, 5))
    return out


def main():
    res = {k: dict(logs=v, fields=check(v)) for k, v in RUNS.items()}
    json.dump(res, open(os.path.join(HERE, "logcheck.json"), "w"), indent=1)
    for k, v in res.items():
        w = max((f["change_after_first_skip"] or 0) for f in v["fields"].values())
        print(f"{k}: largest change after a first skip {w:.2%}")


if __name__ == "__main__":
    main()
