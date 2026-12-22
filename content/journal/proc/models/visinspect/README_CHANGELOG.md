# Visual inspection with few defects — Chmltech Online Journal, Vol. 106, Issue 43

Companion files for *Visual Inspection with Few Defects: Golden Images, Anomaly Detection and Supervised Classifiers Compared on Cost*, paper A3 of the series "AI for smart manufacturing".

| File | What it is |
|---|---|
| `visinspect_V3.py` | The model: golden-image comparison, patch-memory anomaly detection (PatchCore style, simplified), a supervised classifier on pretrained features, the shared threshold rule (1% false rejects on 60 held-out good images), cost scoring, and the four experiments (good images needed, defect images needed, unseen defect kinds, station drift). |
| `results_V3.json` | Output as used in the paper (seed 20261214): AUROC, false-reject rate, miss rate and cost for every setting, with standard deviations across draws. |
| `1cls.csv` | The official VisA one-class split, from github.com/amazon-science/spot-diff (Apache 2.0). |

**Get the images.** Download VisA (about 1.9 GB) from the link in the spot-diff repository (VisA_20220922.tar, CC BY 4.0, Zou et al., 2022) and extract it. The model reads `pcb1`, `capsules`, `cashew` and `macaroni1`; pass `--classes=` for others.

Needs Python 3 with numpy, pillow, scikit-learn, torch and torchvision. A CPU is enough; the first run downloads the ImageNet weights of Wide ResNet-50 from the torchvision site.

**Run it**

    python3 visinspect_V3.py VISA_DIR 1cls.csv                 # about 2 hours on two cores the first time; about 1 hour once features are cached
    python3 visinspect_V3.py VISA_DIR 1cls.csv --classes=pcb1    # one product

**Change the costs.** `PREV` (defect rate, default 1%), `ESC` (cost of an escaped defect relative to a false reject, default 50) and `TARGET_FRR` (default 1%) at the top of the file. Thresholds depend only on `TARGET_FRR`, so the cost of any other `PREV` or `ESC` can also be recomputed from the `frr` and `miss` values in `results_V3.json`: cost = 1000 × ((1 − PREV) × frr + PREV × miss × ESC).

**Your own images.** Put good images in one list and defect images in another, write a CSV in the same layout as `1cls.csv` (object, split, label, image), and run with `--classes=` your object name.

**What it is not.** Images are reduced to 224 × 224 pixels and centre-cropped, and the patch memory uses a random projection and a randomly sampled memory bank of 40,000 patches, so absolute results are below published full-resolution PatchCore. The supervised classifier's defect images come from the same pool it is scored on; the leave-one-kind-out test shows how it does on a kind it has not seen.

## Changelog
- V1 (Dec 14 2026): first issue.
- V2 (Dec 14 2026): drift test no longer lets the threshold images into the memory bank or golden image; the supervised classifier's threshold is set on held-out good images like the one-class methods (its 0.5 cut is kept for reference). V2 is the version used in Draft V1 of the paper.
- V3 (Dec 15 2026): after the red team, with Draft V2 of the paper. Memory bank 40,000 patches; nested one-class draws (4) and 10 supervised draws with standard deviations; supervised classifier in the drift test (3 draws); leave-one-defect-kind-out test.
