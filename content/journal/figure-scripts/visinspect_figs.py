"""Figures for Vol. 106, Issue 43 (provisional number): Visual inspection with few defects (paper A3). V2.
Data: content/journal/proc/models/visinspect/results_V3.json (written by visinspect_V3.py), its feature cache, and the VisA
images for Figure 1.
Usage: python3 visinspect_figs.py VISA_DIR SPLIT_CSV
Changelog
  V1 (Dec 14 2026): first issue (uses model V2 results).
  V2 (Dec 15 2026): model V3 results; Figure 2 one panel per product with draw-to-draw bands; Figure 3 shared legend and
      bands; Figure 4 adds the supervised classifier and states the true size of the shift."""
import base64, io, json, os, re, sys
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from style import *
import style
style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "visual-inspection-with-few-defects-golden-images-anomaly-detection-and-supervised-classifiers-compared-on-cost"
plt.rcParams["text.parse_math"] = False
M = os.path.join(HERE, "..", "proc", "models", "visinspect"); sys.path.insert(0, M)
import visinspect_V3 as vi
RES = json.load(open(os.path.join(M, "results_V3.json")))
R = RES["results"]; CL = RES["classes"]
ROOT, SPLIT = sys.argv[1], sys.argv[2]
INK2 = "#4A5568"
CCOL = {"pcb1": BLUE, "capsules": ORANGE, "cashew": GREEN_D, "macaroni1": NAVY}
CNAME = {"pcb1": "Circuit board (PCB1)", "capsules": "Capsules", "cashew": "Cashew", "macaroni1": "Macaroni"}
NOINSP = 1000 * RES["prevalence"] * RES["escape_cost"]


def save_jpeg(fig, fid, q=82):
    """Save as SVG, re-encoding embedded raster images as JPEG to keep the page light."""
    path = save(fig, SLUG, fid); s = open(path).read()
    def rep(m):
        im = Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert("RGB")
        b = io.BytesIO(); im.save(b, "JPEG", quality=q)
        return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
    s = re.sub(r"data:image/png;base64,([A-Za-z0-9+/=\s]+)", lambda m: rep(m), s)
    open(path, "w").write(s); return path


# ---------- Figure 1: example parts and the patch-memory heat map ----------
net = vi.Net(); rng = np.random.default_rng(vi.SEED)
fig, axs = plt.subplots(len(CL), 3, figsize=(7.6, 2.55 * len(CL)))
for row, c in enumerate(CL):
    tr, teg, tea = vi.read_split(SPLIT, c)
    rows = [r for r in __import__("csv").DictReader(open(SPLIT)) if r["object"] == c and r["split"] == "test" and r["label"] == "anomaly"]
    z = np.load(os.path.join(M, "cache_V1", f"{c}_train.npz")); Ptr = z["patch"].astype(np.float32)
    idx = rng.choice(len(tr), min(200, len(tr)), replace=False)
    bank = Ptr[idx].reshape(-1, vi.PROJ)
    if len(bank) > vi.BANK_MAX: bank = bank[rng.choice(len(bank), vi.BANK_MAX, replace=False)]
    areas = [np.asarray(Image.open(os.path.join(ROOT, r["mask"])).convert("L")).astype(bool).mean() for r in rows]
    bad = rows[int(np.argmax(areas))]
    good = teg[0]
    ims = [vi.load_img(os.path.join(ROOT, good)), vi.load_img(os.path.join(ROOT, bad["image"]))]
    msk = vi.load_img(os.path.join(ROOT, bad["mask"]), lambda im: im.convert("L").point(lambda v: 255 if v > 0 else 0).convert("RGB")).convert("L")
    P, _ = net(ims)
    import torch
    B = torch.tensor(bank); bn = (B * B).sum(1)
    maps = []
    for img in P:
        T = torch.tensor(img); d = (T * T).sum(1)[:, None] + bn[None, :] - 2 * T @ B.T
        maps.append(torch.sqrt(torch.clamp(d.min(1).values, min=0)).numpy().reshape(28, 28))
    lo, hi = np.percentile(maps[0], 50), max(maps[0].max(), maps[1].max())
    heat = np.clip((maps[1] - lo) / (hi - lo + 1e-9), 0, 1)
    heat = np.asarray(Image.fromarray((heat * 255).astype(np.uint8)).resize((224, 224), Image.BILINEAR)) / 255.0
    base = np.asarray(ims[1].convert("L"), np.float32)[..., None].repeat(3, 2) / 255.0
    cm = plt.get_cmap("inferno")(heat)[..., :3]
    over = 0.55 * base + 0.45 * cm
    for j, (im, ttl) in enumerate(((np.asarray(ims[0]), "Good part"), (np.asarray(ims[1]), "Defective part"), (over, "Heat map and marked defect"))):
        ax = axs[row, j]; ax.imshow(im, interpolation="bilinear"); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
        for sp in ax.spines.values(): sp.set_visible(False)
        if row == 0: ax.set_title(ttl, fontsize=9.8)
    axs[row, 2].contour(np.asarray(msk) > 127, levels=[0.5], colors=["#3FE0FF"], linewidths=1.4)
    axs[row, 0].set_ylabel(CNAME[c], fontsize=9.6, color=NAVY)
fig.tight_layout(h_pad=0.6, w_pad=0.4)
save_jpeg(fig, "fig1-example-parts")

# ---------- Figure 2: how many good images the one-class methods need ----------
ks = RES["ks"]
from matplotlib.lines import Line2D
fig, axs = plt.subplots(2, len(CL), figsize=(11.6, 6.2), sharex=True)
for col, c in enumerate(CL):
    oc = R[c]["oneclass"]; kk = [k for k in ks if str(k) in oc]
    for row, q in enumerate(("auroc", "cost")):
        ax = axs[row, col]
        for m, ls, lw in (("PATCH", "-", 2.0), ("GOLD", "--", 1.5)):
            mu = np.array([oc[str(k)][m][q] for k in kk]); sdv = np.array([oc[str(k)][m][q + "_sd"] for k in kk])
            colr = CCOL[c] if m == "PATCH" else GREY
            ax.fill_between(kk, mu - sdv, mu + sdv, color=colr, alpha=0.15, lw=0)
            ax.plot(kk, mu, color=colr, ls=ls, lw=lw, marker="o" if m == "PATCH" else None, ms=4)
        ax.set_xscale("log"); ax.set_xticks(ks); ax.set_xticklabels([str(k) for k in ks], fontsize=8); ax.minorticks_off(); ax.grid(False)
        if row == 0:
            ax.set_title(CNAME[c], fontsize=9.8); ax.set_ylim(0.45, 1.0); ax.axhline(0.5, color=GREY, ls=":", lw=0.9)
        else:
            ax.set_ylim(0, NOINSP * 1.15); ax.axhline(NOINSP, color=GREY, ls=":", lw=1.0)
            ax.set_xlabel("Good images", fontsize=9)
axs[0, 0].set_ylabel("Area under the ROC curve"); axs[1, 0].set_ylabel("Cost per 1,000 parts")
h = [Line2D([], [], color=INK2, lw=2, marker="o", ms=4, label="Patch memory"), Line2D([], [], color=GREY, lw=1.5, ls="--", label="Golden image"),
     Line2D([], [], color=GREY, lw=1.0, ls=":", label="Chance (top) / no inspection (bottom)")]
fig.legend(handles=h, fontsize=8.4, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.05, 1, 1))
save(fig, SLUG, "fig2-good-images-needed")

# ---------- Figure 3: supervised classifier against the number of defect images ----------
ms = RES["ms"]; kmax = str(max(k for k in ks if str(k) in R[CL[0]]["oneclass"]))
fig, axs = plt.subplots(1, len(CL), figsize=(11.0, 3.6), sharey=True)
for ax, c in zip(axs, CL):
    sp = R[c]["supervised"]; mm = [m for m in ms if str(m) in sp]
    mu = np.array([sp[str(m)]["cost"] for m in mm]); sdv = np.array([sp[str(m)]["cost_sd"] for m in mm])
    ax.fill_between(mm, mu - sdv, mu + sdv, color=CCOL[c], alpha=0.15, lw=0)
    ax.plot(mm, mu, color=CCOL[c], marker="o", lw=2.2, label="Supervised")
    ax.axhline(R[c]["oneclass"][kmax]["PATCH"]["cost"], color=CCOL[c], ls="--", lw=1.3, label=f"Patch memory, {kmax} good")
    ax.axhline(R[c]["oneclass"][kmax]["GOLD"]["cost"], color=GREY, ls="-.", lw=1.1, label=f"Golden image, {kmax} good")
    ax.axhline(NOINSP, color=GREY, ls=":", lw=1.0, label="No inspection")
    ax.set_xscale("log"); ax.set_xticks(mm); ax.set_xticklabels([str(m) for m in mm]); ax.minorticks_off(); ax.grid(False)
    ax.set_title(CNAME[c], fontsize=9.8); ax.set_xlabel("Defect images in training")
    ax.set_ylim(0, NOINSP * 1.15)
axs[0].set_ylabel("Cost per 1,000 parts")
h = [Line2D([], [], color=INK2, lw=2.2, marker="o", label="Supervised classifier (band: ±1 SD across draws)"),
     Line2D([], [], color=INK2, lw=1.3, ls="--", label=f"Patch memory, {kmax} good images"),
     Line2D([], [], color=GREY, lw=1.1, ls="-.", label=f"Golden image, {kmax} good images"), Line2D([], [], color=GREY, lw=1.0, ls=":", label="No inspection")]
fig.legend(handles=h, fontsize=8.2, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.02))
fig.tight_layout(rect=(0, 0.08, 1, 1))
save(fig, SLUG, "fig3-defect-images")

# ---------- Figure 4: station drift ----------
CONDS = [("none", "As captured"), ("brighter_20pct", "Lighting 20% brighter"), ("shift_8px_rot3deg", "Part shifted about 2 px, rotated 3°")]
fig, axs = plt.subplots(1, 3, figsize=(12.0, 4.0), sharey=True)
w = 0.26
for ax, meth, ttl in zip(axs, ("PATCH", "GOLD", "SUP"), ("Patch memory", "Golden image", "Supervised, 20 defect images")):
    for j, (cn, lab) in enumerate(CONDS):
        ys = [R[c]["drift"][cn][meth]["cost"] for c in CL]
        ax.bar(np.arange(len(CL)) + (j - 1) * w, ys, w * 0.92, color=[NAVY, BRIGHT, ORANGE][j], label=lab)
    ax.axhline(NOINSP, color=GREY, ls=":", lw=1.2); ax.text(len(CL) - 0.5, NOINSP + 8, "No inspection", ha="right", fontsize=8.2, color=INK2)
    ax.set_xticks(range(len(CL))); ax.set_xticklabels([CNAME[c].replace(" (PCB1)", "") for c in CL], fontsize=8.8)
    ax.set_title(ttl, fontsize=10.2); ax.grid(False)
axs[0].set_ylabel("Cost per 1,000 parts"); axs[0].legend(fontsize=8.2, loc="upper left")
top = max(R[c]["drift"][cn][m]["cost"] for c in CL for cn, _ in CONDS for m in ("PATCH", "GOLD", "SUP"))
axs[0].set_ylim(0, max(NOINSP * 1.3, top * 1.08))
fig.tight_layout()
save(fig, SLUG, "fig4-station-drift")
print("figures written")
