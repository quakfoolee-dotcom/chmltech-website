"""Figures of Vol. 106, Issue 62 (payback of three machines). Reads models/robotpay/results.json. V2 (Dec 23 2026): revised model."""
import json, os, numpy as np
from schem import *
from matplotlib.colors import ListedColormap
H = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(H, "..", "proc", "models", "robotpay", "results.json"))); S = "fixed-robot-mobile-robot-or-leased-humanoid-payback-for-one-tote-moving-job-under-uncertainty"
N = dict(fixed="Conveyor and fixed arm", mobile="Mobile robot", humanoid="Leased humanoid"); C = dict(fixed=NAVY, mobile=BLUE, humanoid=ORANGE)
# ---- schematic
fig, a = canvas(10, 5.2); X0, X1 = 22, 66
head(a, 13, 49.5, "Machine"); head(a, 44, 49.5, "Machining to wash line, 60 m"); head(a, 85, 49.5, "Share of the job's hours, likely")
def tote(x, y, c="#C9A15A"): a.add_patch(Rectangle((x - 1.3, y), 2.6, 1.9, fc=c, ec="#8A6A2B", lw=1))
def man(x, y, c=INK): a.add_patch(Circle((x, y + 6.3), .95, fc=c, ec="none")); a.plot([x, x], [y + 2.6, y + 5.3], color=c, lw=3.4, solid_capstyle="round"); a.plot([x - 1, x, x + 1], [y, y + 2.7, y], color=c, lw=2.2, solid_capstyle="round"); a.plot([x, x + 2], [y + 4.7, y + 3.7], color=c, lw=2.2, solid_capstyle="round")
rows = (("Conveyor and\nfixed arm", 34, ((.42 * .72, "lifting"), (.58, "walking")), 0), ("Mobile robot", 19, ((.42 * .25, ""), (.58 * .92, "walking")), 0), ("Leased humanoid", 4, ((.60 * .75 / 1, "lifting and walking"),), 0))
for (n, y, _, _), sh, note in zip(rows, (.77, .64, None), ("a person puts totes on", "people do most lifting", "at 60% of a person's pace;\nmore robots, or people, do the rest")):
    head(a, 13, y + 4.5, n, fs=10.5); a.plot([X0, X1], [y, y], color="#AEB9C9", lw=1.4)
    if sh: a.add_patch(Rectangle((71, y + 3.2), 28 * sh, 4, fc=BLUE, ec="none")); a.add_patch(Rectangle((71 + 28 * sh, y + 3.2), 28 * (1 - sh), 4, fc="#D9E3EE", ec="none")); txt(a, 71 + 14 * sh, y + 5.2, f"{100 * sh:.0f}% taken over", "white", 9.5)
    else: sh = .45; a.add_patch(Rectangle((71, y + 3.2), 28 * sh, 4, fc=ORANGE, ec="none")); a.add_patch(Rectangle((71 + 28 * sh, y + 3.2), 28 * (1 - sh), 4, fc="#D9E3EE", ec="none")); txt(a, 71 + 14 * sh, y + 5.2, "45% a robot", "white", 9.5)
    txt(a, 71, y + (.9 if "\n" not in note else .3), note, INK, 9, "left")
y = 34; man(24, y); a.add_patch(Rectangle((28, y + 2.2), 29, 1, fc="#AEB9C9", ec="none")); [a.add_patch(Circle((29 + 2.1 * i, y + 2.0), .55, fc="#7C8AA0", ec="none")) for i in range(14)]; [tote(x, y + 3.3) for x in (32, 41, 50)]; a.plot([61, 61, 58.6, 57], [y, y + 5, y + 7.4, y + 5.8], color=NAVY, lw=4, solid_joinstyle="round"); a.add_patch(Rectangle((59.4, y), 3.2, 1.3, fc=NAVY, ec="none"))
y = 19; man(24, y); a.add_patch(FancyBboxPatch((40, y + .9), 7.5, 2.3, boxstyle="round,pad=0,rounding_size=.6", fc=BLUE, ec="none")); [a.add_patch(Circle((x, y + .8), .8, fc=INK, ec="none")) for x in (41.7, 45.8)]; tote(43.7, y + 3.3); arrow(a, (49, y + 2.2), (54.5, y + 2.2)); man(61, y)
y = 4; man(43, y, ORANGE); tote(46, y + 3.2); arrow(a, (49, y + 3.8), (54.5, y + 3.8)); save(fig, S, "s1-one-job-three-machines")
# ---- Figure: value by size of job
fig, a = plt.subplots(figsize=(8.8, 4.8)); names = list(R["cases"])
for i, c in enumerate(names):
    for k, o in (("fixed", -.25), ("mobile", 0), ("humanoid", .25)):
        q = np.array(R["cases"][c][k]["npv"]) / 1e3; a.plot([i + o] * 2, [q[1], q[5]], color=C[k], lw=1.6); a.plot([i + o] * 2, [q[2], q[4]], color=C[k], lw=8, solid_capstyle="butt"); a.scatter(i + o, q[3], s=30, color="white", edgecolor=C[k], lw=1.6, zorder=4)
for k in N: a.plot([], [], color=C[k], lw=8, label=N[k])
a.axhline(0, color=INK, lw=1.2); a.set_xticks(range(5), ["1,250 h\n1 shift", "2,500 h\n2 shifts", "4,000 h\n2 shifts", "6,000 h\n3 shifts", "12,000 h\n3 shifts"]); a.set_xlabel("Size of the job, person-hours a year"); a.set_ylabel("Net present value, $ thousand"); a.legend(loc="upper left"); a.grid(axis="x", visible=False); a.yaxis.set_major_formatter(lambda v, p: f"{v:,.0f}".replace("-", "−")); save(fig, S, "fig1-value-by-size-of-job")
# ---- Figure: map
m = np.array(R["map"]["m"]); w = m.argmax(2); h, q = np.array(R["map"]["h"]), np.array(R["map"]["q"]) * 100; assert 3 not in w
fig, a = plt.subplots(figsize=(8.4, 4.4)); a.pcolormesh(h, q, w, cmap=ListedColormap(["#EEF1F5", "#7088B5", "#A9D0EA"]), vmin=-.5, vmax=2.5, shading="nearest"); a.grid(False)
for x, y, t in ((1800, 20, "No machine\npays"), (5400, 22, "Mobile robot"), (7900, 5, "Conveyor and\nfixed arm")): a.text(x, y, t, ha="center", va="center", color=NAVY, fontweight="600", fontsize=11.5)
a.set_xticks(range(1000, 9001, 1000), [f"{x:,}" for x in range(1000, 9001, 1000)]); a.set_xlabel("Size of the job, person-hours a year"); a.set_ylabel("Chance a year that\nthe job moves or ends, %"); save(fig, S, "fig2-which-machine-is-best")
# ---- Figure: maker to plant
fig, a = plt.subplots(figsize=(8.8, 3.9)); L = [(n, x) for n, x, _ in R["maker"]]; y = np.arange(len(L))[::-1]; v = np.array([x[1] for x in L]) / 1e3; a.barh(y, v, color=[GREEN_D if x > 0 else ORANGE for x in v], height=.62); a.axvline(0, color=INK, lw=1.2); a.set_yticks(y, [x[0] if i == 0 else "+ " + x[0][0].lower() + x[0][1:] if not x[0].startswith("Vancouver") else "+ " + x[0] for i, x in enumerate(L)]); a.set_xlim(-125, 155)
for yy, x in zip(y, v): a.text(x + (3 if x > 0 else -3), yy, f"{x:+.0f}".replace("-", "−"), va="center", ha="left" if x > 0 else "right", color=INK, fontsize=10)
a.set_xlabel("Gain or loss a year from one robot, $ thousand"); a.grid(axis="y", visible=False); a.xaxis.set_major_formatter(lambda v, p: f"{v:.0f}".replace("-", "−")); save(fig, S, "fig3-from-the-illustration-to-a-plant")
# ---- Figure: sensitivity
NM = dict(stop="Chance the job ends", wage="Labor cost", arm="Price of the arm cell", f_lift="Share of lifting taken over", f_walk="Share of walking taken over", conv="Price of the conveyor", m_lift="Share of lifting taken over", m_pace="Pace against a person", m_up="Running time", h_site="Site preparation", h_dep="Deployment fee", m_inv="Price of the robot", walk="Share that is walking", m_walk="Share of walking taken over", h_pace="Pace against a person", h_up="Running time", h_fee="Lease price", h_help="Helper time")
fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.2), sharex=True, gridspec_kw=dict(wspace=1.02))
for a, k in zip(ax, N):
    T = sorted(zip(R["sobol"][k]["T"], R["K"]), reverse=True)[:5]; a.barh(range(5), [t[0] for t in T], color=C[k], height=.6); a.set_yticks(range(5), [NM[t[1]] for t in T], fontsize=9.5); a.invert_yaxis(); a.set_title(N[k], loc="left"); a.set_xlim(0, .6); a.grid(axis="y", visible=False); a.set_xlabel("Total effect"); print(k, T)
save(fig, S, "fig4-what-drives-the-result")
