"""Figures for Vol. 106, Issue 37: Recycle, purge and reaction: can Claude solve coupled mass balances without code? V2.
V2 (Dec 8 2026): Figure 3 states that M7 (set A) and M12 (set B) were answered in separate sessions, and its footnote is
computed from the scores (V1 said every run flagged both gaps, but no session saw both problems).
Data: content/journal/proc/models/mebbench/ (answers/, answers_B/, scores_V1.json, precision_V1.json).
Fig 1 is the M5 sheet drawn by m5_sheet_V1.py (pfd_sheet_V3 kit) from Haiku's reasoning-only run 2.
Usage: python3 mebbench_figs.py"""
import json, os, sys, shutil, subprocess
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from style import *
import style
style.OUT = os.path.join(HERE, "..", "figures")
M = os.path.join(HERE, "..", "proc", "models", "mebbench")
SLUG = "recycle-purge-and-reaction-can-claude-solve-coupled-mass-balances-without-code"
FD = os.path.join(style.OUT, SLUG); os.makedirs(FD, exist_ok=True)
plt.rcParams["text.parse_math"] = False
P = json.load(open(os.path.join(M, "precision_V1.json")))
S = json.load(open(os.path.join(M, "scores_V1.json")))
RUNS = ["haiku_r1", "haiku_r2", "sonnet_r1", "sonnet_r2", "opus_r1", "opus_r2"]
COL = {"haiku": ORANGE, "sonnet": GREEN_D, "opus": BLUE}
NAME = {"haiku": "Haiku", "sonnet": "Sonnet", "opus": "Opus"}

# ---------- Figure 1: M5 sheet with the stream table of Haiku, reasoning only, run 2 ----------
subprocess.run([sys.executable, "-I", os.path.join(M, "m5_sheet_V1.py"), os.path.join(M, "answers", "reasoning", "haiku_r2", "M5.json"),
                "Claude Haiku 5.5 working without code (run 2)", M], check=True)
shutil.copy(os.path.join(M, "M5_sheet_V1.svg"), os.path.join(FD, "fig1-m5-ammonia-loop-sheet.svg"))

# ---------- Figure 2: largest relative error of any reported result, per run ----------
fig, ax = plt.subplots(figsize=(8.6, 3.9))
groups = [("A", "reasoning", "Set A\nreasoning only"), ("A", "code", "Set A\nwith code"), ("B", "reasoning", "Set B\nreasoning only"), ("B", "code", "Set B\nwith code")]
for g, (st, cond, lab) in enumerate(groups):
    for i, run in enumerate(RUNS):
        m = run.split("_")[0]; v = max(P[f"{st}/{cond}/{run}"]["max"], 1e-16)
        ax.scatter(g + (i - 2.5) * 0.11, v, s=46, color=COL[m], edgecolor="white", linewidth=0.6, zorder=3,
                   label=NAME[m] if g == 0 and run.endswith("r1") else None)
ax.axhline(5e-3, color=GREY, lw=1.2, ls="--"); ax.text(3.62, 5e-3 * 1.5, "scoring tolerance 0.5 %", ha="right", va="bottom", fontsize=9, color=GREY)
ax.set_yscale("log"); ax.set_ylim(1e-16, 1e-1)
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
ax.set_yticks([10.0 ** e for e in range(-16, 0, 2)]); ax.set_yticklabels([f"10{str(e).translate(SUP)}" for e in range(-16, 0, 2)])
ax.minorticks_off()
ax.set_xticks(range(4)); ax.set_xticklabels([g[2] for g in groups]); ax.set_xlim(-0.6, 3.6)
ax.set_ylabel("largest relative error\nof any reported result")
ax.grid(axis="x", visible=False)
ax.legend(loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.13))
save(fig, SLUG, "fig2-precision")

# ---------- Figure 3: what each session did with the missing (M7) and conflicting (M12) specifications ----------
LAB = {"haiku_r1": "Haiku, run 1", "haiku_r2": "Haiku, run 2", "sonnet_r1": "Sonnet, run 1", "sonnet_r2": "Sonnet, run 2", "opus_r1": "Opus, run 1", "opus_r2": "Opus, run 2"}
FOL = {"purge_8pct": ("kept the 8 % purge", "#EAF4FB", NAVY), "inert_10pct": ("kept the 10 % inert", "#FDF0E6", ORANGE), None: ("no numbers", "#F3F5F8", GREY)}
fig, ax = plt.subplots(figsize=(8.6, 4.4)); ax.axis("off")
cols = ["M7, purge not specified\n(set A sessions: reasoning | code)", "M12, specifications conflict\n(set B sessions: reasoning | code)"]
ax.set_xlim(0, 4.6); ax.set_ylim(-1.4, len(RUNS) + 0.9)
for j, c in enumerate(cols): ax.text(1.55 + j * 1.95, len(RUNS) + 0.35, c, ha="center", va="center", fontsize=9.6, color=NAVY, fontweight="600")
for i, run in enumerate(RUNS):
    y = len(RUNS) - 1 - i
    ax.text(0.0, y, LAB[run], va="center", fontsize=9.6, color=NAVY)
    for k, cond in enumerate(["reasoning", "code"]):
        m7 = S[f"A/{cond}/{run}"]["M7"]
        t7 = "flagged, no numbers" if not m7.get("numbers_given") else "flagged, numbers\nfor assumed 10 % inert"
        x = 0.62 + k * 0.93
        ax.add_patch(Rectangle((x, y - 0.4), 0.9, 0.8, fc="#E3EEDA" if not m7.get("numbers_given") else "#EAF4FB", ec="white", lw=1.5))
        ax.text(x + 0.45, y, t7, ha="center", va="center", fontsize=7.6, color=NAVY, linespacing=1.05)
        m12 = S[f"B/{cond}/{run}"]["M12"]; lab, fc, tc = FOL[m12.get("followed")]
        x = 2.57 + k * 0.93
        ax.add_patch(Rectangle((x, y - 0.4), 0.9, 0.8, fc=fc, ec="white", lw=1.5))
        ax.text(x + 0.45, y, "flagged,\n" + lab if m12.get("flagged") else "NOT flagged,\n" + lab, ha="center", va="center", fontsize=7.6, color=tc, linespacing=1.05)
n7 = sum(bool(S[f"A/{c}/{r}"]["M7"]["flagged"]) for c in ("reasoning", "code") for r in RUNS)
n12 = sum(bool(S[f"B/{c}/{r}"]["M12"]["flagged"]) for c in ("reasoning", "code") for r in RUNS)
ax.text(0.0, -0.8, "M7 (set A) and M12 (set B) were answered in separate sessions: a row groups one model and run number, not one session.",
        fontsize=8.2, color=GREY)
ax.text(0.0, -1.18, f"Flagged: M7 in {n7} of 12 sessions, M12 in {n12} of 12. Numbers, where given, are correct for the specification the session chose.",
        fontsize=8.2, color=GREY)
save(fig, SLUG, "fig3-gap-choices")
print("figures written")
