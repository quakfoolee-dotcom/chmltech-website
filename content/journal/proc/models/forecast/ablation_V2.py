"""Does gradient boosting owe its lead to what it knows about the season and events? The same model without any seasonal or calendar input. Writes fc_nocal_*.npz and ablation_V2.json."""
import numpy as np, json, lgbm
from multiprocessing import Pool; from ckpt import Keep
_f = lgbm.feats
def feats(D, o, h, idx): X = _f(D, o, h, idx); X[:, [11, 12, 13, 17, 18, 19, 20, 21]] = 0; return X      # last year's weeks, week of the year, events, SNAP days, holidays
lgbm.feats = feats
def store(st): np.savez_compressed(f"fc_nocal_{st}.npz", mu=lgbm.forecast(st, np.load(f"pick_{st}.npy"))); return st
if __name__ == "__main__":
    with Pool(2) as p: Keep("ablation.keep").run(p, store, ("CA_1", "TX_2", "WI_3"))
    from score_V2 import load, ST, O; r = {}
    for h in (4, 13):
        A = {s: load(s) for s in ST}; Y = np.concatenate([np.stack([A[s][0][:, o + 1:o + 1 + h].sum(1) for o in O[26:78]]) for s in ST], 1)
        for nm, g in (("ses", lambda s: A[s][3]["ses"]), ("lgb", lambda s: A[s][3]["lgb"]), ("nocal", lambda s: np.load(f"fc_nocal_{s}.npz")["mu"])): F = np.concatenate([g(s)[26:78, :, :h].sum(2) for s in ST], 1); r[f"{nm}|{h}"] = float(np.abs(Y - F).sum() / Y.sum())
    json.dump(r, open("ablation_V2.json", "w")); print(r)
