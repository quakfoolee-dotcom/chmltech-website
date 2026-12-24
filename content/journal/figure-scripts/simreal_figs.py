"""Figures of Vol. 106, Issue 61 (trained in simulation, tested elsewhere). Reads models/simreal/results.json and scenes.npz. V1 (Dec 23 2026)."""
import json, os, numpy as np
from schem import *
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(H, "..", "proc", "models", "simreal"); R = json.load(open(os.path.join(M, "results.json"))); Z = np.load(os.path.join(M, "scenes.npz")); AM = lambda t: t.replace("Neighbour", "Neighbor").replace("grey", "gray"); S = "trained-in-simulation-tested-elsewhere-how-a-picking-robot-loses-its-skill-and-what-wins-it-back"
AR = ["clean", "looks", "mech", "informed"]; NM = dict(clean="Tidy scene only", looks="+ varied looks", mech="+ varied mechanics", informed="+ marks and neighbors", rule="Written rule", perfect="Pose known exactly"); CO = dict(clean=ORANGE, looks=BRIGHT, mech=BLUE, informed=NAVY, rule=GREEN_D, perfect=GREY)
def pic(a, im, x, y, w): a.imshow(im, cmap="gray", vmin=0, vmax=1, extent=[x, x + w, y, y + w], zorder=2, interpolation="nearest"); a.add_patch(Rectangle((x, y), w, w, fc="none", ec=NAVY, lw=1.2, zorder=3))
# ---- schematic: the cell and one pick
fig, a = canvas(10, 4.4); LM = (0, 100, 0, 44)
for i, (h, b) in enumerate((("1 Picture", "camera above the tray"), ("2 Score", "every place and angle"), ("3 Pick", "close, lift, swing"), ("4 Outcome", "held or dropped"))): head(a, 12.5 + 25 * i, 41.5, h, fs=11.5); txt(a, 12.5 + 25 * i, 38.6, b, INK, 9.5)
pic(a, Z["ex_im"], 2.5, 13, 20); p = np.array(Z["ex_score"], float); a.imshow(p, cmap="Blues", extent=[27.5, 47.5, 13, 33], vmin=0, vmax=1, zorder=2, interpolation="nearest"); a.add_patch(Rectangle((27.5, 13), 20, 20, fc="none", ec=NAVY, lw=1.2, zorder=3)); txt(a, 37.5, 10.6, "darker: more likely to hold", INK, 9.5); txt(a, 12.5, 10.6, "one steel bracket, 70 mm long", INK, 9.5)
gx, gy, ga = Z["ex_g"]; cx, cy = 37.5 + gx / .16 * 20, 23 + gy / .16 * 20; a.scatter(cx, cy, marker="+", s=130, color=ORANGE, lw=2.2, zorder=5)
for x in (23.3, 48.3, 73.3): arrow(a, (x, 23), (x + 3.4, 23))
a.add_patch(Rectangle((53, 14), 19, 1.1, fc="#8A94A6", ec="none")); a.add_patch(Rectangle((60, 20.5), 5, 4, fc="#B8C2D0", ec=INK, lw=1)); [a.add_patch(Rectangle((x, 19.8), 1.6, 8.5, fc=NAVY, ec="none")) for x in (58.2, 65.2)]; a.add_patch(Rectangle((57.4, 28.3), 10.2, 2.4, fc=NAVY, ec="none")); arrow(a, (62.5, 15.8), (62.5, 19.4), ORANGE); arrow(a, (68.7, 29.5), (72.2, 29.5), ORANGE, st="<|-|>"); txt(a, 62.5, 10.6, "lift 100 mm, move out and back", INK, 9.5)
for y, h, c in ((25, "Held", GREEN_D), (15, "Dropped, or\nmissed", ORANGE)): box(a, 79, y, 17, 7, h, fc="white", ec=c)
box(a, 2.5, 1, 95, 6.6, "In training the outcome of 24,000 practice picks is fed back to the scoring network. In testing nothing is fed back.", fc="#F3F5F9", ec=GREY, hs=10); save(fig, S, "s1-one-pick")
# ---- pictures: training sets and test site
fig, a = canvas(10, 7.6); rows = (("clean", "Tidy scene"), ("mech", "Varied looks\nand mechanics"), ("informed", "+ marks and\nneighbors"), ("site", "The site\n(test only)"))
for i, (k, n) in enumerate(rows):
    y = 57.5 - 18.7 * i; head(a, 8.5, y + 8.5, n, fs=10.5)
    for j in range(5): pic(a, Z["im_" + k][j], 18 + 16.6 * j, y, 15.6)
save(fig, S, "s2-what-each-robot-saw")
# ---- results: by condition
fig, a = plt.subplots(figsize=(9, 6.6)); HARD = ("Dim light", "Low lamp with shadows", "Pale tray", "Marked tray"); C = [c for i, c in enumerate(R["cond"]) if c["group"] not in HARD or R["cond"][i + 1]["group"] != c["group"]]; keys = ["clean", "looks", "mech", "informed", "rule", "rule2", "perfect2"]; V = np.array([[c[k] for k in keys] for c in C]) * 100
from matplotlib.colors import LinearSegmentedColormap
cm = LinearSegmentedColormap.from_list("h", ["#C8553D", "#F0C9A8", "#F6F5F1", "#BBD9EC", "#0B6FA4"]); a.imshow(V, cmap=cm, vmin=0, vmax=100, aspect="auto")
for i in range(V.shape[0]):
    for j in range(V.shape[1]): a.text(j, i, f"{int(V[i, j] + .5 + 1e-9)}", ha="center", va="center", fontsize=9, color="white" if V[i, j] > 88 or V[i, j] < 12 else INK)
a.set_xticks(range(7), ["Tidy\nscene only", "+ varied\nlooks", "+ varied\nmechanics", "+ marks and\nneighbors", "Written\nrule", "Rule, grip\nmoved", "Grip moved,\npose known"], fontsize=9.3); a.xaxis.tick_top(); a.set_yticks(range(len(C)), [AM(c["label"]) for c in C], fontsize=9.2); a.tick_params(length=0); a.grid(False); [s.set_visible(False) for s in a.spines.values()]
b = [i for i, c in enumerate(C) if c["first"]]; [a.axhline(i - .5, color="white", lw=3) for i in b]; [a.axvline(x, color="white", lw=5) for x in (3.5, 5.5)]; save(fig, S, "fig2-success-by-condition")
# ---- the gap
fig, a = plt.subplots(figsize=(8.6, 3.9)); K = ["clean", "looks", "mech", "informed", "rule", "rule2"]; CO["rule2"] = GREEN_D; T, Q = R["home"], R["site"]
for i, k in enumerate(K):
    a.plot([i, i], [100 * T[k]["m"], 100 * Q[k]["m"]], color="#C5CEDB", lw=6, solid_capstyle="round", zorder=1); a.scatter(i, 100 * T[k]["m"], s=80, color="white", edgecolor=CO[k], lw=2.2, zorder=3); a.scatter(i, 100 * Q[k]["m"], s=80, color=CO[k], zorder=3); a.text(i + .11, 100 * Q[k]["m"], f"{int(100 * Q[k]['m'] + .5)}%", va="center", color=INK, fontsize=10.5); a.text(i + .11, 100 * T[k]["m"], f"{int(100 * T[k]['m'] + .5)}%", va="center", color=INK, fontsize=10.5)
    if "seeds" in Q[k]: a.scatter([i - .13] * 3, [100 * v for v in Q[k]["seeds"]], s=13, color=CO[k], alpha=.6)
a.axhline(100 * Q["perfect2"]["m"], color=GREY, ls="--", lw=1.4, zorder=0, label="The site, grip moved and pose known exactly"); a.scatter([], [], s=80, color="white", edgecolor=INK, lw=2.2, label="Tidy test scene"); a.scatter([], [], s=80, color=INK, label="The site"); a.scatter([], [], s=13, color=INK, alpha=.6, label="Each of three networks")
a.set_xticks(range(6), ["Tidy scene\nonly", "+ varied\nlooks", "+ varied\nmechanics", "+ marks and\nneighbors", "Written\nrule", "Rule, grip\nmoved"]); a.set_xlim(-.4, 5.6); a.set_ylim(0, 107); a.set_ylabel("Parts held, %"); a.legend(loc="lower left", ncols=2, fontsize=9); a.grid(axis="x", visible=False); save(fig, S, "fig1-the-gap")
# ---- where to hold
fig, a = plt.subplots(figsize=(8.6, 3.7)); W = R["where"]; a.plot(W["off"], [100 * v for v in W["held"]], color=NAVY, marker="o"); a.axvline(0, color=GREY, ls="--", lw=1.2); a.text(-.6, 8, "balance\npoint", ha="right", fontsize=9.3, color="#5B6680")
for x, t, c, d in ((15.2, "Where the rule was taught", ORANGE, (17.5, 91)), (3.2, "Moved 12 mm", GREEN_D, (5.6, 101))): v = 100 * W["held"][[round(o, 1) for o in W["off"]].index(x)]; a.scatter(x, v, s=110, color=c, zorder=4); a.annotate(f"{t}: {v:.0f}%", (x, v), d, color=c, fontsize=10.5, va="center", arrowprops=dict(arrowstyle="-", color=c, lw=1, shrinkB=5))
a.set_xlabel("Grip along the long leg, mm from the balance point"); a.set_ylabel("Parts held at the site, %"); a.set_ylim(0, 108); save(fig, S, "fig3-where-to-hold")
# ---- confidence
fig, a = plt.subplots(figsize=(8.6, 3.9)); K = ["clean", "looks", "mech", "informed"]
for i, k in enumerate(K):
    for o, D, lab in ((-.19, R["home"], "Tidy test scene"), (.19, R["site"], "The site")): a.bar(i + o, 100 * D[k]["conf"], width=.34, color="#DCE4EE", label="How sure the network was" if i == 0 and o < 0 else None); a.bar(i + o, 100 * D[k]["m"], width=.2, color=BLUE if o < 0 else ORANGE, label=f"Parts held: {lab[0].lower() + lab[1:]}" if i == 0 else None)
a.set_xticks(range(4), ["Tidy scene\nonly", "+ varied\nlooks", "+ varied\nmechanics", "+ marks and\nneighbors"]); a.set_ylim(0, 122); a.set_yticks(range(0, 101, 20)); a.set_ylabel("%"); a.legend(loc="upper center", ncols=3, fontsize=9.3); a.grid(axis="x", visible=False); save(fig, S, "fig4-sure-and-wrong")
# ---- site practice
fig, a = plt.subplots(figsize=(8.6, 4)); x = [0, 1, 2, 3]; Y = R["tune"]
for k, lab, c in (("mech", "Started from varied looks and mechanics", BLUE), ("clean", "Started from the tidy scene", ORANGE), ("scratch", "No simulation at all", GREY)):
    m = ([100 * np.mean(R["tune_ref"][k + "_none"])] if k != "scratch" else [np.nan]) + [100 * np.mean(Y[k][n]) for n in ("50", "200", "800")]; a.plot(x, m, color=c, marker="o", label=lab)
    for i, n in enumerate(("50", "200", "800"), 1): a.scatter([i] * len(Y[k][n]), [100 * v for v in Y[k][n]], color=c, s=14, alpha=.5)
a.axhline(100 * R["site"]["perfect2"]["m"], color=GREY, ls="--", lw=1.4); a.text(0, 100 * R["site"]["perfect2"]["m"] + 1.2, "grip moved and pose known exactly", fontsize=9.3, color="#5B6680", va="bottom"); a.axhline(100 * R["site"]["rule"]["m"], color=GREEN_D, ls=":", lw=1.6); a.text(.42, 100 * R["site"]["rule"]["m"] - 1.2, "written rule", fontsize=9.3, color=GREEN_D, va="top", ha="center")
a.set_xticks(x, ["None", "50", "200", "800"]); a.set_xlabel("Practice picks at the site"); a.set_ylabel("Parts held at the site, %"); a.set_ylim(0, 104); a.legend(loc="lower right"); a.grid(axis="x", visible=False); save(fig, S, "fig5-practice-at-the-site")
