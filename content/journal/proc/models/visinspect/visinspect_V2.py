"""Visual quality inspection with few good parts: golden image, patch-memory anomaly detection and a supervised classifier
compared on cost (V2, Dec 14 2026). Chmltech Online Journal, Vol. 106, Issue 43. Paper A3 of the series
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

Usage: python3 visinspect_V2.py VISA_DIR SPLIT_CSV [--classes pcb1,capsules,...]
  VISA_DIR holds the extracted VisA folders (pcb1/Data/Images/...); SPLIT_CSV is 1cls.csv.
Needs numpy, pillow, scikit-learn, torch and torchvision (CPU is enough; the first run downloads the network weights).
Features are cached in ./cache_V1/ so reruns are fast.

Changelog
  V1 (Dec 14 2026): first issue.
  V2 (Dec 14 2026): station-drift test no longer lets the 60 threshold-setting good images into the memory bank or the golden
      image (they were in both, which set both thresholds too low); the supervised classifier's threshold is set like the
      one-class methods', at a 1% false-reject rate on 60 held-out good images (its 0.5 cut rejected almost nothing and
      missed most defects with few defect images); the 0.5-cut cost is kept for reference.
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
REPS, SEED = 3, 20261214
TARGET_FRR, PREV, ESC = 0.01, 0.01, 50.0
BANK_MAX, PROJ = 10000, 256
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
    for k in KS:
        rows = {"GOLD": [], "PATCH": []}
        for r_ in range(REPS):
            perm = rng.permutation(len(tr)); val = perm[:60]; pool = perm[len(val):]
            if k > len(pool): continue
            idx = rng.choice(pool, k, replace=False)
            bank = Ptr[idx].reshape(-1, PROJ)
            if len(bank) > BANK_MAX: bank = bank[rng.choice(len(bank), BANK_MAX, replace=False)]
            sv, sg, sb = patch_scores(bank, Ptr[val]), patch_scores(bank, Pg), patch_scores(bank, Pa)
            rows["PATCH"].append(one_class("PATCH", sv, sg, sb))
            gv, gg, gb = gold_scores(Gtr[idx], Gtr[val]), gold_scores(Gtr[idx], Gg), gold_scores(Gtr[idx], Ga)
            rows["GOLD"].append(one_class("GOLD", gv, gg, gb))
        res["oneclass"][k] = {m: {q: float(np.mean([x[q] for x in v])) for q in v[0]} for m, v in rows.items() if v}
        print(f"  {cls} k={k:3d} " + "  ".join(f"{m} AUROC {d['auroc']:.3f} cost {d['cost']:.1f}" for m, d in res["oneclass"][k].items()), flush=True)
    # ---- supervised: good train images + M defect images taken from the test defects; scored on the remaining test images
    for M in MS:
        rows = []
        for r_ in range(REPS):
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
            res["supervised"][M] = {q: float(np.mean([x[q] for x in rows])) for q in rows[0] if q != "at_half"}
            res["supervised"][M]["at_half_cost"] = float(np.mean([x["at_half"]["cost"] for x in rows]))
            print(f"  {cls} M={M:3d} SUP AUROC {res['supervised'][M]['auroc']:.3f} cost {res['supervised'][M]['cost']:.1f}", flush=True)
    # ---- station drift: test images with changed lighting or position, all good train images in the bank
    shifts = {"brighter_20pct": lambda im: ImageEnhance.Brightness(im).enhance(1.2),
              "shift_8px_rot3deg": lambda im: im.rotate(3, translate=(8, 8), fillcolor=(0, 0, 0))}
    perm = rng.permutation(len(tr)); val = perm[:60]; pool = perm[60:]          # threshold images kept out of the reference
    bank = Ptr[pool].reshape(-1, PROJ); Gref = Gtr[pool]
    if len(bank) > BANK_MAX: bank = bank[rng.choice(len(bank), BANK_MAX, replace=False)]
    thr_p = float(np.quantile(patch_scores(bank, Ptr[val]), 1 - TARGET_FRR)); thr_g = float(np.quantile(gold_scores(Gref, Gtr[val]), 1 - TARGET_FRR))
    res["drift"] = {}
    for nm, fn in shifts.items():
        Pg2, _, Gg2 = features(net, root, teg, f"{cls}_testgood_{nm}", cache, fn)
        Pa2, _, Ga2 = features(net, root, tea, f"{cls}_testbad_{nm}", cache, fn)
        res["drift"][nm] = {"PATCH": outcome(patch_scores(bank, Pg2), patch_scores(bank, Pa2), thr_p),
                            "GOLD": outcome(gold_scores(Gref, Gg2), gold_scores(Gref, Ga2), thr_g)}
    res["drift"]["none"] = {"PATCH": outcome(patch_scores(bank, Pg), patch_scores(bank, Pa), thr_p),
                            "GOLD": outcome(gold_scores(Gref, Gg), gold_scores(Gref, Ga), thr_g)}
    print(f"  {cls} drift " + json.dumps({k: {m: round(v['cost'], 1) for m, v in d.items()} for k, d in res['drift'].items()}), flush=True)
    return res


def main(argv):
    root, split = argv[0], argv[1]
    classes = CLASSES
    for a in argv:
        if a.startswith("--classes="): classes = a.split("=", 1)[1].split(",")
    cache = os.path.join(HERE, "cache_V1"); os.makedirs(cache, exist_ok=True)
    net = Net(); rng = np.random.default_rng(SEED); t0 = time.time()
    out = dict(version="V2", seed=SEED, classes=classes, ks=KS, ms=MS, reps=REPS, target_frr=TARGET_FRR, prevalence=PREV,
               escape_cost=ESC, bank_max=BANK_MAX, projection=PROJ, results={})
    for c in classes:
        print(c, flush=True)
        out["results"][c] = run_class(net, root, split, c, cache, rng)
        print(f"  ({time.time() - t0:.0f} s)", flush=True)
        json.dump(out, open(os.path.join(HERE, "results_V2.json"), "w"), indent=1)
    print("wrote results_V2.json")


if __name__ == "__main__":
    main(sys.argv[1:])
