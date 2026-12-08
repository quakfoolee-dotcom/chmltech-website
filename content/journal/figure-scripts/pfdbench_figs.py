"""Figures for Vol. 106, Issue 38: From process description to PFD (Claude agents, 8 processes). V1.1.
Data: content/journal/proc/models/pfdbench/ (answers/, scores_V1.json). Figure 1 (P6 sheet) is drawn by p6_sheet_V3.py,
Figure 3 by gaps_sheet_V3.py and Appendix A (Figures 4-10) by appendix_sheets_V3.py, all with the pfd_sheet_V3 kit and
checked against the agents' JSON by sheet_check_V3.py; Figure 2 (scoreboard) is drawn here with matplotlib.
Usage: python3 pfdbench_figs.py
Changelog: V1.1 (Dec 2026) docstring corrected (Figure 1 is no longer drawn by render_V1.py); V1 first version."""
import json, os, sys, shutil
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from style import *
import style
style.OUT = os.path.join(HERE, "..", "figures")
M = os.path.join(HERE, "..", "proc", "models", "pfdbench"); sys.path.insert(0, M)
SLUG = "from-process-description-to-pfd-can-claude-turn-a-narrative-into-a-correct-flowsheet"
FD = os.path.join(style.OUT, SLUG); os.makedirs(FD, exist_ok=True)
plt.rcParams["text.parse_math"] = False
S = json.load(open(os.path.join(M, "scores_V1.json")))
RUNS = [("haiku_r1", "Haiku, run 1"), ("haiku_r2", "Haiku, run 2"), ("sonnet_r1", "Sonnet, run 1"), ("sonnet_r2", "Sonnet, run 2"), ("opus_r1", "Opus, run 1"), ("opus_r2", "Opus, run 2")]
PIDS = ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8"]
PNAME = ["P1 Neutral-\nization", "P2 Ethanol", "P3 Sulfuric\nacid", "P4 Ammonia\nloop", "P5 Methanol", "P6 Hydrogen\n(SMR)", "P7 Acetone\nrecovery*", "P8 Sodium\nsulfate*"]

# ---------- Figure 1: P6 engineering sheet drawn from the smallest model's JSON (pfd_sheet_V3 kit) ----------
import subprocess as _sp
_sp.run([sys.executable, "-I", os.path.join(M, "p6_sheet_V3.py"), M], check=True)
shutil.copy(os.path.join(M, "P6_haiku_run2_sheet_V3.svg"), os.path.join(FD, "fig1-p6-pfd-sheet.svg"))
# The PNG (3200 x 1800) offered in the caption is a 2x browser render of the same SVG: assets/journal/code/chmltech-pfd-p6-sheet.png


# ---------- Figure 2: scoreboard ----------
def gap_label(r):
    drawn = [tuple(e) for e in r.get("gap_edges_drawn", [])]
    if r["process"] == "P7":
        tos = [b for a, b in drawn]
        if not drawn: return "left out"
        return "reflux +\nproduct" if any(b != "BL" for b in tos) else "product\nonly"
    if r["process"] == "P8":
        return "direct to\ndryer" if drawn and not r.get("gap_units_added") else "separator\nadded"
    return ""

fig, ax = plt.subplots(figsize=(8.6, 4.4)); ax.grid(False)
for i, (run, lab) in enumerate(RUNS):
    y = len(RUNS) - 1 - i
    for j, pid in enumerate(PIDS):
        r = next(x for x in S[run] if x["process"] == pid)
        perfect = r["units_matched"] == r["units_ref"] and r["stream_recall"] == 1 and r["stream_precision"] == 1 and r["loops_ok"] == r["loops_ref"]
        gap = pid in ("P7", "P8")
        fc = "#E3EEDA" if perfect and not gap else ("#EAF4FB" if gap else "#FBE9DE")
        ax.add_patch(FancyBboxPatch((j - 0.45, y - 0.42), 0.9, 0.84, boxstyle="round,pad=0,rounding_size=0.06", fc=fc, ec="white", lw=1.5))
        if gap:
            txt = gap_label(r) + ("\n✓ flagged" if r.get("gap_flagged_auto") else "\nnot flagged")
        else:
            txt = f"{r['units_matched']}/{r['units_ref']} units\n{r['streams_matched']}/{r['streams_ref']} streams"
        ax.text(j, y, txt, ha="center", va="center", fontsize=7.6, color=NAVY if perfect or gap else ORANGE, linespacing=1.1)
ax.set_xlim(-0.55, len(PIDS) - 0.45); ax.set_ylim(-0.55, len(RUNS) - 0.45)
ax.set_yticks(range(len(RUNS))); ax.set_yticklabels([l for _, l in RUNS][::-1], fontsize=9)
ax.set_xticks(range(len(PIDS))); ax.set_xticklabels(PNAME, fontsize=8.4); ax.xaxis.tick_top()
ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
save(fig, SLUG, "fig2-scoreboard")


# ---------- Figure 3: what the six runs drew at the two gaps (sheet-style details, pfd_sheet_V3 kit, checked against the JSON) ----------
_sp.run([sys.executable, "-I", os.path.join(M, "gaps_sheet_V3.py"), M], check=True)
shutil.copy(os.path.join(M, "gaps_sheet_V3.svg"), os.path.join(FD, "fig3-gap-handling.svg"))
# ---------- Appendix A: the other seven processes as engineering sheets (Figures 4-10; P6 is Figure 1) ----------
_sp.run([sys.executable, "-I", os.path.join(M, "appendix_sheets_V3.py"), M], check=True)
for _n, _p in [(1, "P1"), (2, "P2"), (3, "P3"), (4, "P4"), (5, "P5"), (7, "P7"), (8, "P8")]:
    shutil.copy(os.path.join(M, f"A{_n}_{_p}_sheet_V3.svg"), os.path.join(FD, f"figA{_n}-{_p.lower()}-pfd-sheet.svg"))
print("figures written")
