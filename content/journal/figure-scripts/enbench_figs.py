"""Figures for Vol. 106, Issue 40: Energy balances and property data: does Claude know its steam tables? V2 (Dec 8 2026: the
Figure 3 label of the given-data line now says the printed heat capacities were means from 25 °C labelled as bed means).
Data: content/journal/proc/models/enbench/ (answers/, scores_V1.json, references_V1.json).
Fig 1 is the sheet drawn by en_sheet_V1.py (pfd_sheet_V3 kit) from Haiku's own-data run 2.  Usage: python3 enbench_figs.py
V3 (Dec 8 2026): Figure 1 split into Figures 1 (E1-E4) and 2 (E5-E8), drawn by en_sheet_V2.py; property errors now Figure 3, converter outlet Figure 4."""
import json, os, sys, shutil, subprocess
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from style import *
import style
style.OUT = os.path.join(HERE, "..", "figures")
M = os.path.join(HERE, "..", "proc", "models", "enbench")
SLUG = "energy-balances-and-property-data-does-claude-know-its-steam-tables"
FD = os.path.join(style.OUT, SLUG); os.makedirs(FD, exist_ok=True)
plt.rcParams["text.parse_math"] = False
S = json.load(open(os.path.join(M, "scores_V1.json"))); R = json.load(open(os.path.join(M, "references_V1.json")))
RUNS = ["haiku_r1", "haiku_r2", "sonnet_r1", "sonnet_r2", "opus_r1", "opus_r2"]
COL = {"haiku": ORANGE, "sonnet": GREEN_D, "opus": BLUE}; NAME = {"haiku": "Haiku", "sonnet": "Sonnet", "opus": "Opus"}
CONDS = [("given", "Data given,\nreasoning only"), ("own", "Own data,\nreasoning only"), ("code", "Own data,\nwith code")]

# ---------- Figures 1 and 2: the eight problems as two sheets, E1-E4 and E5-E8 (V2: was one sheet) ----------
subprocess.run([sys.executable, "-I", os.path.join(M, "en_sheet_V2.py"), os.path.join(M, "answers", "own", "haiku_r2"),
                "Claude Haiku 5.5 working from its own data, no code (run 2)", M], check=True)
shutil.copy(os.path.join(M, "EN_sheet_E1-E4_V2.svg"), os.path.join(FD, "fig1-energy-problems-e1-e4.svg"))
shutil.copy(os.path.join(M, "EN_sheet_E5-E8_V2.svg"), os.path.join(FD, "fig2-energy-problems-e5-e8.svg"))

# ---------- Figure 4: E4 outlet temperature, every session ----------
fig, ax = plt.subplots(figsize=(8.6, 3.8))
tt, tg = R["true"]["E4"]["T_out_C"], R["given"]["E4"]["T_out_C"]
ax.axhspan(tt - 2, tt + 2, color=LIGHT, alpha=0.7, lw=0)
ax.axhline(tt, color=NAVY, lw=1.2); ax.text(2.55, tt - 0.6, f"true value {tt:.1f} °C (±2 K band)", ha="right", va="top", fontsize=9, color=NAVY)
ax.axhline(tg, color=GREY, lw=1.2, ls="--"); ax.text(2.55, tg + 0.4, f"result of the printed heat capacities (means from 25 °C, labelled as bed means) {tg:.1f} °C", ha="right", va="bottom", fontsize=9, color=GREY)
for g, (c, lab) in enumerate(CONDS):
    for i, r in enumerate(RUNS):
        m = r.split("_")[0]; v = json.load(open(os.path.join(M, "answers", c, r, "E4.json")))["results"]["T_out_C"]
        ax.scatter(g + (i - 2.5) * 0.1, v, s=46, color=COL[m], edgecolor="white", lw=0.6, zorder=3, label=NAME[m] if g == 0 and r.endswith("r1") else None)
ax.set_xticks(range(3)); ax.set_xticklabels([l for _, l in CONDS]); ax.set_xlim(-0.5, 2.6); ax.set_ylim(504, 518)
ax.set_ylabel("bed outlet temperature (°C)"); ax.grid(axis="x", visible=False)
ax.legend(loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.14))
save(fig, SLUG, "fig4-converter-outlet")

# ---------- Figure 3: error of every property value the agents supplied ----------
PL = [("E1", "cp_mean_water_kJ_per_kgK", "cp water 20–80 °C"), ("E2", "h_fg_kJ_per_kg", "h_fg 1.5 bar"), ("E2", "cp_cw_kJ_per_kgK", "cp water 25–35 °C"),
      ("E3", "cp_mean_air_kJ_per_kgK", "cp air 200–600 °C"), ("E3", "h_sat_vapour_10bar_kJ_per_kg", "h_g 10 bar"), ("E3", "h_feedwater_kJ_per_kg", "h water 105 °C"),
      ("E4", "dHf_NH3_kJ_per_mol", "ΔH_f NH3"), ("E5", "cp_hot_mean_kJ_per_kgK", "cp water 90–150 °C"), ("E5", "cp_cold_mean_kJ_per_kgK", "cp water 40–78 °C"),
      ("E6", "h_f_10bar_kJ_per_kg", "h_f 10 bar"), ("E6", "h_f_2bar_kJ_per_kg", "h_f 2 bar"), ("E6", "h_fg_2bar_kJ_per_kg", "h_fg 2 bar"),
      ("E7", "h_sat_vapour_5bar_kJ_per_kg", "h_g 5 bar"), ("E7", "cp_water_kJ_per_kgK", "cp water 20–69 °C")]
fig, ax = plt.subplots(figsize=(8.6, 4.2))
for j, (p, k, lab) in enumerate(PL):
    for c, mk in (("own", "o"), ("code", "D")):
        for i, r in enumerate(RUNS):
            e = S[f"{c}/{r}"][p]["property_errors"][k]; m = r.split("_")[0]
            off = (-0.18 if c == "own" else 0.18) + (i - 2.5) * 0.025
            ax.scatter(j + off, max(e, 1e-7), s=22, marker=mk, color=COL[m] if c == "own" else "white", edgecolor=COL[m], lw=1.0, zorder=3)
ax.axhline(0.01, color=GREY, ls="--", lw=1.2); ax.text(len(PL) - 0.5, 0.0125, "scoring tolerance 1 %", ha="right", fontsize=9, color=GREY)
ax.set_yscale("log"); ax.set_ylim(1e-7, 0.05)
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
ax.set_yticks([10.0 ** e for e in range(-7, -1)]); ax.set_yticklabels([f"10{str(e).translate(SUP)}" for e in range(-7, -1)]); ax.minorticks_off()
ax.set_xticks(range(len(PL))); ax.set_xticklabels([l for _, _, l in PL], rotation=45, ha="right", fontsize=8.6)
ax.set_ylabel("relative error of the\nvalue the agent used"); ax.grid(axis="x", visible=False)
from matplotlib.lines import Line2D
h = [Line2D([], [], marker="o", ls="", color=COL[m], label=NAME[m]) for m in COL] + \
    [Line2D([], [], marker="o", ls="", color=GREY, label="own data, reasoning only"), Line2D([], [], marker="D", ls="", mfc="white", mec=GREY, label="own data, with code")]
ax.legend(handles=h, loc="upper center", ncol=5, bbox_to_anchor=(0.5, 1.16), fontsize=8.6)
save(fig, SLUG, "fig3-property-errors")
print("figures written")
