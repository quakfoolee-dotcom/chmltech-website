"""Figures of Vol. 106, Issue 52 (vehicle routing, B3). Reads models/routing/results_V3.json and redraws one day with routing_V3.py.
V1 (Dec 22 2026): first version. V2 (Dec 22 2026): planned departure times; the dispatcher parks a truck on light days; margins for both planners.
V3 (Dec 23 2026): results of routing_V3.py; the dispatcher with six areas is the yardstick; the formula added."""
import json, os, sys, numpy as np
from style import *
plt.rcParams["axes.axisbelow"] = True
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(H, "..", "proc", "models", "routing"); sys.path.insert(0, M); R = json.load(open(os.path.join(M, "results_V3.json")))["summary"]
SLUG = "vehicle-routing-for-a-small-delivery-fleet-a-better-solver-or-better-stop-times"
INF = [("flat", "Flat 15 minutes"), ("rule", "Rule of thumb"), ("average", "Learned averages"), ("formula", "Formula with\norder size"), ("boost", "Machine learning")]
# ---------- Figure 1: cost and punctuality
PL = [("terrplain5", "Next-nearest stop", GREY, "s"), ("terr5", "Always five trucks", BRIGHT, "D"), ("park5", "Dispatcher, five areas", GREEN_D, "o"), ("park6", "Dispatcher, six areas", NAVY, "o"), ("park6+15%", "Dispatcher, six areas, times + 15%", NAVY, "^"), ("solver", "Solver, any truck", ORANGE, "o"), ("solver+15%", "Solver, times + 15%", ORANGE, "^")]
fig, ax = plt.subplots(figsize=(8.8, 4.5))
for k, lab, c, m in PL:
    q = [(R[f"{k}|{i}"]["cost_stop"], 100 * R[f"{k}|{i}"]["ontime"]) for i, _ in INF[:4] if f"{k}|{i}" in R]; ax.plot(*zip(*q), color=c, lw=1.1, alpha=.55); ax.scatter(*zip(*q), color=c, marker=m, s=[26, 46, 66, 90][-len(q):], label=lab, zorder=3)
ax.set_xlabel("Cost per stop, C$"); ax.set_ylabel("Stops served inside their time window, %"); ax.legend(loc="lower right", fontsize=9); save(fig, SLUG, "fig1-cost-and-punctuality")
# ---------- Figure 2: one day's routes under two plans
import routing_V3 as V
C, terr, LN = V.setup(2, (4, 5, 6, 7)); r = np.random.default_rng([2, 1003]); i, q = C.orders(r); sv, T = LN["average"]; z = sv(i, q); A = V.park(C, i, q, z, T, V.plan_territory(C, i, q, z, T, terr[6])); B, _ = V.plan_solver(C, i, q, z, T, V.ITS)
fig, ax = plt.subplots(1, 2, figsize=(9.4, 4.6), sharey=True, gridspec_kw=dict(wspace=.04)); co = [BLUE, ORANGE, GREEN_D, "#8E6CCF", "#B23A48", BRIGHT, NAVY]
for a, P, t in ((ax[0], A, "Dispatcher, six areas"), (ax[1], B, "Solver, any truck")):
    d = 0
    for k, rt in enumerate(P): xy = C.xy[np.r_[0, i[np.array(rt) - 1] + 1, 0]]; a.plot(xy[:, 1], xy[:, 0], color=co[k], lw=1.5); a.scatter(xy[1:-1, 1], xy[1:-1, 0], color=co[k], s=16, zorder=3); d += C.D[np.r_[0, i[np.array(rt) - 1] + 1], np.r_[i[np.array(rt) - 1] + 1, 0]].sum()
    a.scatter(*C.xy[0][::-1], marker="s", s=70, color=NAVY, zorder=5); a.set_title(f"{t}: {len(P)} trucks, {d:.0f} km"); a.set_aspect(1.53); a.grid(False); a.set_xticks([]); a.set_yticks([])
    for s in ("left", "bottom"): a.spines[s].set_visible(False)
save(fig, SLUG, "fig2-one-day"); print("fig2", [len(a) for a in A], [len(a) for a in B])
# ---------- Figure 3: what better times do to punctuality
fig, ax = plt.subplots(figsize=(9.4, 4)); x = np.arange(5)
for j, (k, lab, c) in enumerate((("park6", "Dispatcher, six areas", NAVY), ("solver", "Solver", ORANGE), ("park6+15%", "Dispatcher, times + 15%", GREY), ("solver+15%", "Solver, times + 15%", GREEN_D))):
    v = [100 * (1 - R[f"{k}|{i}"]["ontime"]) if f"{k}|{i}" in R else np.nan for i, _ in INF]; ax.bar(x + (j - 1.5) * .21, v, .19, color=c, label=lab)
    for a, b in zip(x, v):
        if b == b: ax.text(a + (j - 1.5) * .21, b + .08, f"{b:.1f}", ha="center", fontsize=8, color=NAVY)
ax.set_xticks(x, [n for _, n in INF]); ax.set_ylabel("Stops served late, %"); ax.set_xlabel("What the plan knows about the time at a stop"); ax.grid(axis="x", visible=False); ax.legend(loc="upper right"); save(fig, SLUG, "fig3-late-stops")
# ---------- Figure 4: how a day goes late


L = json.load(open(os.path.join(M, "extra_V3.json")))["along"]; fig, ax = plt.subplots(1, 2, figsize=(9.4, 3.8), gridspec_kw=dict(wspace=.22))
for k, lab, c in (("flat", "Flat 15 minutes", GREY), ("average", "Learned averages", ORANGE), ("padded", "Learned averages + 15%", GREEN_D)):
    v = L[k][:16]; x = np.arange(1, len(v) + 1); ax[0].plot(x, [b for _, b, _ in v], color=c, label=lab); ax[1].plot(x, [100 * a for a, _, _ in v], color=c, label=lab)
ax[0].axhline(0, color=NAVY, lw=1); ax[0].set_ylabel("Minutes behind the plan"); ax[1].set_ylabel("Stops served late, %"); ax[1].set_ylim(0, None)
for a in ax: a.set_xlabel("Position of the stop in the route"); a.set_xticks([1, 4, 8, 12, 16])
ax[0].legend(loc="lower left"); save(fig, SLUG, "fig4-how-a-day-goes-late")
