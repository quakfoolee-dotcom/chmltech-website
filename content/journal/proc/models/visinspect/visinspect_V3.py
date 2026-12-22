"""Visual quality inspection with few good parts: golden image, patch-memory anomaly detection and a supervised classifier
compared on cost (V3, Dec 15 2026). Chmltech Online Journal, Vol. 106, Issue 43. Paper A3 of the series
"AI for smart manufacturing".

Data: Amazon's VisA dataset (Zou, Jeong, Pemula, Zhang & Dabeer, 2022; CC BY 4.0) with its official one-class split
(split_csv/1cls.csv from github.com/amazon-science/spot-diff). Object classes used: CLASSES below.

Methods (all on images resized to 256 px and centre-cropped to 224 px):
  GOLD   golden image: per-pixel mean and spread of the good training images (after a light blur); a part's score is the
         99th percentile of its per-pixel z-scores. Classical machine vision, no learning beyond averaging.
  PATCH  patch-memory anomaly detection in the style of PatchCore (Roth et al., 2022): features of an ImageNet-pretrained
         Wide ResNet-50 (layers 2 and 3, 3x3 neighbourhood averaging), a memory bank of good-image patches, and a part's score
         is the largest distance from any of its patches to the nearest good patch. Needs good images only.
  SUP    supervised classifier: logistic regression on pooled features of the same network, trained on good images and
         M defect images.
Decision threshold for GOLD and PATCH is set from good images only (held-out good images, target false-reject rate 1%);
for SUP it is set the same way, on held-out good images the classifier was not trained on (V2; V1 used its 0.5 probability). Cost: an escaped defect costs ESC units, a falsely rejected good part 1 unit,
at a defect rate of PREV; reported per 1,000 parts.

Usage: python3 visinspect_V3.py VISA_DIR SPLIT_CSV [--classes pcb1,capsules,...]
  VISA_DIR holds the extracted VisA folders (pcb1/Data/Images/...); SPLIT_CSV is 1cls.csv.
Needs numpy, pillow, scikit-learn, torch and torchvision (CPU is enough; the first run downloads the network weights).
Features are cached in ./cache_V1/ so reruns are fast.

Changelog
  V1 (Dec 14 2026): first issue.
  V2 (Dec 14 2026): station-drift test no longer lets the 60 threshold-setting good images into the memory bank or the golden
      image (they were in both, which set both thresholds too low); the supervised classifier's threshold is set like the
      one-class methods', at a 1% false-reject rate on 60 held-out good images (its 0.5 cut rejected almost nothing and
      missed most defects with few defect images); the 0.5-cut cost is kept for reference.
  V3 (Dec 15 2026): after the red team. Memory bank cap raised from 10,000 to 40,000 patches; one-class draws nested across
      the number of good images (same threshold images, growing subsets) and raised to 4; supervised draws raised to 10;
      standard deviations stored; supervised classifier added to the drift test (20 defect images, trained on unaltered
      images); drift test averaged over 3 draws; a leave-one-defect-kind-out test added (classifier trained on 20 defects
      that exclude a kind, scored on held-out images of that kind, against the same with the kind included and the patch
      memory).
"""
import csv, json, os, sys, time
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
import torch, torchvision
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

HERE = os.path.dirname(os.path.abspath(__file__))
CLASSES = ["pcb1", "capsules", "cashew", "macaroni1"]
KS = [5, 10, 20, 50, 100, 200]          # good training images
MS = [5, 10, 20, 50]                   # defect images for the supervised classifier
REPS, REPS_SUP, REPS_DRIFT, SEED = 4, 10, 3, 20261214
TARGET_FRR, PREV, ESC = 0.01, 0.01, 50.0
BANK_MAX, PROJ = 40000, 256
torch.set_num_threads(2)
MEAN, STD = np.array([0.485, 0.456, 0.406]), np.array([0.229, 0.224, 0.225])


def load_img(path, shift=None):
    im = Image.open(path).convert("RGB")
    if shift: im = shift(im)
    w, h = im.size; s = 256 / min(w, h)
    im = im.resize((round(w * s), round(h * s)), Image.BILINEAR)
    w, h = im.size; l, t = (w - 224) // 2, (h - 224) // 2
    return im.crop((l, t, l + 224, t + 224))


class Net:
    def __init__(self):
        m = torchvision.models.wide_resnet50_2(weights="IMAGENET1K_V1").eval()
        self.m = m
        g = torch.Generator().manual_seed(SEED)
        self.P = torch.randn(512 + 1024, PROJ, generator=g) / np.sqrt(PROJ)   # fixed random projection to cut memory and time

    @torch.no_grad()
    def __call__(self, ims):
        x = torch.tensor(np.stack([(np.asarray(i, np.float32) / 255 - MEAN) / STD for i in ims]), dtype=torch.float32).permute(0, 3, 1, 2)
        m = self.m
        x = m.maxpool(m.relu(m.bn1(m.conv1(x)))); x = m.layer1(x); f2 = m.layer2(x); f3 = m.layer3(f2)
        a2 = torch.nn.functional.avg_pool2d(f2, 3, 1, 1)
        a3 = torch.nn.functional.interpolate(torch.nn.functional.avg_pool2d(f3, 3, 1, 1), size=f2.shape[-2:], mode="bilinear", align_corners=False)
        p = torch.cat([a2, a3], 1).permute(0, 2, 3, 1)                 # N, 28, 28, 1536
        patches = (p @ self.P).reshape(len(ims), -1, PROJ)            # N, 784, 256
        pooled = torch.cat([f3.mean((2, 3)), f3.amax((2, 3))], 1)    # N, 2048 for the supervised classifier
        return patches.numpy().astype(np.float32), pooled.numpy().astype(np.float32)


def gray(ims):
    return np.stack([np.asarray(i.convert("L").filter(ImageFilter.GaussianBlur(2)), np.float32) / 255 for i in ims])


def read_split(path, cls):
    rows = [r for r in csv.DictReader(open(path)) if r["object"] == cls]
    tr = [r["image"] for r in rows if r["split"] == "train" and r["label"] == "normal"]
    teg = [r["image"] for r in rows if r["split"] == "test" and r["label"] == "normal"]
    tea = [r["image"] for r in rows if r["split"] == "test" and r["label"] == "anomaly"]
    return tr, teg, tea


def features(net, root, paths, tag, cache, shift=None):
    f = os.path.join(cache, f"{tag}.npz")
    if os.path.exists(f):
        z = np.load(f); return z["patch"], z["pooled"], z["gray"]
    P, Q, G = [], [], []
    for i in range(0, len(paths), 16):
        ims = [load_img(os.path.join(root, p), shift) for p in paths[i:i + 16]]
        a, b = net(ims); P.append(a); Q.append(b); G.append(gray(ims))
    P, Q, G = np.concatenate(P), np.concatenate(Q), np.concatenate(G)
    np.savez(f, patch=P.astype(np.float16), pooled=Q, gray=G.astype(np.float16))
    return P.astype(np.float16), Q, G.astype(np.float16)


def stats(rows, skip=()):
    out = {}
    for q in rows[0]:
        if q in skip: continue
        v = [x[q] for x in rows]; out[q] = float(np.mean(v)); out[q + "_sd"] = float(np.std(v, ddof=1)) if len(v) > 1 else 0.0
    return out


def kinds_of(root, cls):
    """Defect kinds per anomaly image, from VisA's image_anno.csv."""
    return {r["image"]: set(r["label"].split(",")) for r in csv.DictReader(open(os.path.join(root, cls, "image_anno.csv"))) if r["label"] != "normal"}


def sup_fit(Qgood, Qbad, Qval):
    X = np.r_[Qgood, Qbad]; y = np.r_[np.zeros(len(Qgood)), np.ones(len(Qbad))]
    mu, sd = X.mean(0), X.std(0) + 1e-6
    clf = LogisticRegression(C=0.1, class_weight="balanced", max_iter=3000).fit((X - mu) / sd, y)
    f = lambda Q: clf.predict_proba((Q - mu) / sd)[:, 1]
    return f, float(np.quantile(f(Qval), 1 - TARGET_FRR))


def patch_scores(bank, test, chunk=4096):
    """Largest nearest-neighbour distance per image (PatchCore image score)."""
    B = torch.tensor(bank, dtype=torch.float32); bn = (B * B).sum(1)
    out = []
    for img in test:
        T = torch.tensor(img, dtype=torch.float32)
        d = (T * T).sum(1)[:, None] + bn[None, :] - 2 * T @ B.T
        out.append(float(torch.sqrt(torch.clamp(d.min(1).values, min=0)).max()))
    return np.array(out)


def gold_scores(train_gray, test_gray):
    mu = train_gray.astype(np.float32).mean(0); sd = train_gray.astype(np.float32).std(0) + 0.02
    z = np.abs(test_gray.astype(np.float32) - mu) / sd
    return np.percentile(z.reshape(len(z), -1), 99, axis=1)


def outcome(scores_good, scores_bad, thr):
    frr = float(np.mean(scores_good > thr)); miss = float(np.mean(scores_bad <= thr))
    cost = 1000 * ((1 - PREV) * frr * 1.0 + PREV * miss * ESC)
    return dict(frr=frr, miss=miss, cost=cost)


def one_class(name, s_val, s_good, s_bad):
    thr = float(np.quantile(s_val, 1 - TARGET_FRR))
    r = outcome(s_good, s_bad, thr)
    r["auroc"] = float(roc_auc_score(np.r_[np.zeros(len(s_good)), np.ones(len(s_bad))], np.r_[s_good, s_bad]))
    return r


def run_class(net, root, split, cls, cache, rng):
    tr, teg, tea = read_split(split, cls)
    Ptr, Qtr, Gtr = features(net, root, tr, f"{cls}_train", cache)
    Pg, Qg, Gg = features(net, root, teg, f"{cls}_testgood", cache)
    Pa, Qa, Ga = features(net, root, tea, f"{cls}_testbad", cache)
    res = dict(n_train=len(tr), n_test_good=len(teg), n_test_bad=len(tea), oneclass={}, supervised={})
    # ---- one-class methods vs number of good images; 60 good training images are held out for setting the threshold
    perms = [rng.permutation(len(tr)) for _ in range(REPS)]          # nested draws: same threshold images, growing subsets
    for k in KS:
        rows = {"GOLD": [], "PATCH": []}
        for r_ in range(REPS):
            perm = perms[r_]; val = perm[:60]; pool = perm[len(val):]
            if k > len(pool): continue
            idx = pool[:k]
            bank = Ptr[idx].reshape(-1, PROJ)
            if len(bank) > BANK_MAX: bank = bank[rng.choice(len(bank), BANK_MAX, replace=False)]
            sv, sg, sb = patch_scores(bank, Ptr[val]), patch_scores(bank, Pg), patch_scores(bank, Pa)
            rows["PATCH"].append(one_class("PATCH", sv, sg, sb))
            gv, gg, gb = gold_scores(Gtr[idx], Gtr[val]), gold_scores(Gtr[idx], Gg), gold_scores(Gtr[idx], Ga)
            rows["GOLD"].append(one_class("GOLD", gv, gg, gb))
        res["oneclass"][k] = {m: stats(v) for m, v in rows.items() if v}
        print(f"  {cls} k={k:3d} " + "  ".join(f"{m} AUROC {d['auroc']:.3f} cost {d['cost']:.1f}" for m, d in res["oneclass"][k].items()), flush=True)
    # ---- supervised: good train images + M defect images taken from the test defects; scored on the remaining test images
    for M in MS:
        rows = []
        for r_ in range(REPS_SUP):
            if M >= len(tea) - 10: continue
            bad_tr = rng.choice(len(tea), M, replace=False); bad_te = np.setdiff1d(np.arange(len(tea)), bad_tr)
            perm = rng.permutation(len(tr)); val, fit = perm[:60], perm[60:]      # same threshold rule as the one-class methods
            X = np.r_[Qtr[fit], Qa[bad_tr]]; y = np.r_[np.zeros(len(fit)), np.ones(M)]
            mu, sd = X.mean(0), X.std(0) + 1e-6
            clf = LogisticRegression(C=0.1, class_weight="balanced", max_iter=3000).fit((X - mu) / sd, y)
            pg = clf.predict_proba((Qg - mu) / sd)[:, 1]; pb = clf.predict_proba((Qa[bad_te] - mu) / sd)[:, 1]
            pv = clf.predict_proba((Qtr[val] - mu) / sd)[:, 1]
            o = outcome(pg, pb, float(np.quantile(pv, 1 - TARGET_FRR)))
            o["at_half"] = outcome(pg, pb, 0.5)                                    # the classifier's own 0.5 cut, for reference
            o["auroc"] = float(roc_auc_score(np.r_[np.zeros(len(pg)), np.ones(len(pb))], np.r_[pg, pb]))
            rows.append(o)
        if rows:
            res["supervised"][M] = stats(rows, skip=("at_half",))
            res["supervised"][M]["at_half_cost"] = float(np.mean([x["at_half"]["cost"] for x in rows]))
            print(f"  {cls} M={M:3d} SUP AUROC {res['supervised'][M]['auroc']:.3f} cost {res['supervised'][M]['cost']:.1f}", flush=True)
    # ---- station drift: test images with changed lighting or position; references and thresholds set on unaltered images
    shifts = {"brighter_20pct": lambda im: ImageEnhance.Brightness(im).enhance(1.2),
              "shift_8px_rot3deg": lambda im: im.rotate(3, translate=(8, 8), fillcolor=(0, 0, 0))}
    imgs = {"none": (Pg, Qg, Gg, Pa, Qa, Ga)}
    for nm, fn in shifts.items():
        Pg2, Qg2, Gg2 = features(net, root, teg, f"{cls}_testgood_{nm}", cache, fn)
        Pa2, Qa2, Ga2 = features(net, root, tea, f"{cls}_testbad_{nm}", cache, fn)
        imgs[nm] = (Pg2, Qg2, Gg2, Pa2, Qa2, Ga2)
    drows = {nm: {"PATCH": [], "GOLD": [], "SUP": []} for nm in imgs}
    for r_ in range(REPS_DRIFT):
        perm = rng.permutation(len(tr)); val = perm[:60]; pool = perm[60:]
        bank = Ptr[pool].reshape(-1, PROJ); Gref = Gtr[pool]
        if len(bank) > BANK_MAX: bank = bank[rng.choice(len(bank), BANK_MAX, replace=False)]
        thr_p = float(np.quantile(patch_scores(bank, Ptr[val]), 1 - TARGET_FRR)); thr_g = float(np.quantile(gold_scores(Gref, Gtr[val]), 1 - TARGET_FRR))
        bad_tr = rng.choice(len(tea), 20, replace=False); bad_te = np.setdiff1d(np.arange(len(tea)), bad_tr)
        f, thr_s = sup_fit(Qtr[pool], Qa[bad_tr], Qtr[val])
        for nm, (g_P, g_Q, g_G, a_P, a_Q, a_G) in imgs.items():
            drows[nm]["PATCH"].append(outcome(patch_scores(bank, g_P), patch_scores(bank, a_P), thr_p))
            drows[nm]["GOLD"].append(outcome(gold_scores(Gref, g_G), gold_scores(Gref, a_G), thr_g))
            drows[nm]["SUP"].append(outcome(f(g_Q), f(a_Q[bad_te]), thr_s))
    res["drift"] = {nm: {m: stats(v) for m, v in d.items()} for nm, d in drows.items()}
    print(f"  {cls} drift " + json.dumps({k: {m: round(v['cost'], 1) for m, v in d.items()} for k, d in res['drift'].items()}), flush=True)
    # ---- unseen defect kinds: train the classifier on 20 defects that exclude kind K, score on held-out images of K
    kinds = kinds_of(root, cls); lab = [kinds.get(p, set()) for p in tea]
    allk = sorted(set().union(*lab)); res["unseen"] = {}
    perm = rng.permutation(len(tr)); val = perm[:60]; pool = perm[60:]
    bank = Ptr[pool[:200]].reshape(-1, PROJ)
    if len(bank) > BANK_MAX: bank = bank[rng.choice(len(bank), BANK_MAX, replace=False)]
    thr_p = float(np.quantile(patch_scores(bank, Ptr[val]), 1 - TARGET_FRR)); sb_all = patch_scores(bank, Pa)
    for K in allk:
        hasK = np.array([K in l for l in lab]); nK = int(hasK.sum())
        if nK < 6 or nK > 0.6 * len(tea): continue
        rows = {"unseen": [], "seen": [], "patch": []}
        for r_ in range(5):
            iK = rng.permutation(np.where(hasK)[0]); held, restK = iK[:nK // 2], iK[nK // 2:]
            notK = np.where(~hasK)[0]
            for mode in ("unseen", "seen"):
                cand = notK if mode == "unseen" else np.r_[notK, restK]
                if len(cand) < 20: continue
                btr = rng.choice(cand, 20, replace=False)
                f, thr_s = sup_fit(Qtr[pool], Qa[btr], Qtr[val])
                rows[mode].append(float(np.mean(f(Qa[held]) <= thr_s)))
            rows["patch"].append(float(np.mean(sb_all[held] <= thr_p)))
        res["unseen"][K] = dict(n=nK, **{f"miss_{m}": float(np.mean(v)) for m, v in rows.items() if v})
    print(f"  {cls} unseen kinds " + json.dumps({k: {m: round(x, 2) for m, x in v.items()} for k, v in res['unseen'].items()}), flush=True)
    return res


def main(argv):
    root, split = argv[0], argv[1]
    classes = CLASSES
    for a in argv:
        if a.startswith("--classes="): classes = a.split("=", 1)[1].split(",")
    cache = os.path.join(HERE, "cache_V1"); os.makedirs(cache, exist_ok=True)
    net = Net(); rng = np.random.default_rng(SEED); t0 = time.time()
    out = dict(version="V3", seed=SEED, classes=classes, ks=KS, ms=MS, reps=REPS, reps_sup=REPS_SUP, reps_drift=REPS_DRIFT, target_frr=TARGET_FRR, prevalence=PREV,
               escape_cost=ESC, bank_max=BANK_MAX, projection=PROJ, results={})
    for c in classes:
        print(c, flush=True)
        out["results"][c] = run_class(net, root, split, c, cache, rng)
        print(f"  ({time.time() - t0:.0f} s)", flush=True)
        json.dump(out, open(os.path.join(HERE, "results_V3.json"), "w"), indent=1)
    print("wrote results_V3.json")


if __name__ == "__main__":
    main(sys.argv[1:])
