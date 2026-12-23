"""Run jobs in parallel and keep every finished one on disk, so that an interrupted run continues where it stopped."""
import os, pickle
class Keep:
    def __init__(s, file): s.file = file; s.d = pickle.load(open(file, "rb")) if os.path.exists(file) else {}
    def run(s, pool, f, jobs):
        todo = [j for j in jobs if (f.__name__, repr(j)) not in s.d]
        for j, r in pool.imap_unordered(_do, [(f, j) for j in todo], chunksize=1):
            s.d[f.__name__, repr(j)] = r
            with open(s.file + ".tmp", "wb") as h: pickle.dump(s.d, h)
            os.replace(s.file + ".tmp", s.file)
        return [s.d[f.__name__, repr(j)] for j in jobs]
def _do(a): f, j = a; return j, f(j)
