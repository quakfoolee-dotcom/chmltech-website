"""Schematic drawings for the five Track B papers (Vol. 106, Issues 50-54). They explain set-ups and ideas; only the ones that say so carry results.
Run: python3 trackb_schematics.py [paper number]
V1 (Dec 22 2026): first version, 16 drawings, added with Draft V3 of the papers."""
import sys, os, numpy as np
from style import *
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, FancyArrowPatch, Arc
plt.rcParams["axes.axisbelow"] = True
PALE, PALEO, PALEG, INK = "#EAF2F9", "#FCEFE6", "#EEF6E2", "#33415C"
S50 = "do-machine-learning-and-pretrained-models-beat-simple-forecasts-a-test-on-3000-products"
S51 = "what-is-a-better-forecast-worth-accuracy-safety-stock-and-inventory-cost-on-real-sales"
S52 = "vehicle-routing-for-a-small-delivery-fleet-a-better-solver-or-better-stop-times"
S53 = "how-many-options-should-a-small-manufacturer-offer-the-cost-of-variety-and-what-order-data-can-tell"
S54 = "designing-a-lighter-bracket-with-few-simulations-what-ai-assisted-design-adds-and-where-it-misleads"

def canvas(w, h):                                          # drawing area in tenths of an inch
    fig = plt.figure(figsize=(w, h)); a = fig.add_axes([0, 0, 1, 1]); a.set_xlim(0, w * 10); a.set_ylim(0, h * 10); a.axis("off"); a.set_aspect("equal"); return fig, a
def box(a, x, y, w, h, head="", body="", fc=PALE, ec=BLUE, hs=10.5, bs=9.5, lw=1.3):
    a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=.9", fc=fc, ec=ec, lw=lw))
    if head and body: a.text(x + w / 2, y + h - 1.6, head, ha="center", va="top", color=NAVY, fontsize=hs, fontweight="600"); a.text(x + w / 2, y + h - 4.2 - 1.75 * head.count("\n"), body, ha="center", va="top", color=INK, fontsize=bs, linespacing=1.3)
    elif head: a.text(x + w / 2, y + h / 2, head, ha="center", va="center", color=NAVY, fontsize=hs, fontweight="600", linespacing=1.3)
def arrow(a, p, q, c=NAVY, lw=1.6, rad=0, ls="-", st="-|>"): a.add_patch(FancyArrowPatch(p, q, arrowstyle=st, mutation_scale=12, color=c, lw=lw, ls=ls, connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0))
def txt(a, x, y, s, c=INK, fs=9.5, ha="center", va="center", **k): return a.text(x, y, s, color=c, fontsize=fs, ha=ha, va=va, linespacing=1.3, **k)
def head(a, x, y, s, ha="center", fs=11): txt(a, x, y, s, NAVY, fs, ha, fontweight="600")

# ================================================================ Issue 50: forecasts
def f50():
    fig, a = canvas(9.6, 3.5); X0, now0, wk = 20, 48, .92
    for i, (y, lab) in enumerate(((26, "Forecast 1"), (20.5, "Forecast 2"), (15, "Forecast 3"), (5.5, "Forecast 52"))):
        n = now0 + (i if i < 3 else 9) * 2.6; txt(a, X0 - 1.5, y + 1.5, lab, NAVY, 9.5, "right"); a.add_patch(Rectangle((X0, y), n - X0, 3, fc="#BFD9EA", ec="none")); a.add_patch(Rectangle((n, y), 4 * wk, 3, fc=ORANGE, ec="none")); a.add_patch(Rectangle((n + 4 * wk, y), 9 * wk, 3, fc="#F6D3BD", ec="none")); a.plot([n, n], [y - .7, y + 3.7], color=NAVY, lw=2)
    for d in (0, 1, 2): a.add_patch(Circle((X0 + 14, 12.6 - 1.3 * d), .28, color=GREY))
    txt(a, X0 + 14, 31.5, "known: sales so far, last prices", BLUE, 9.5); txt(a, 49, 33.6, "end of the week: forecast made", NAVY, 9.5, "right"); a.plot([48, 48], [30, 32.2], color=NAVY, lw=1)
    a.annotate("next 4 weeks,\nmain score", (49.8, 29), (57, 32), color=ORANGE, fontsize=9.5, ha="left", va="center", arrowprops=dict(arrowstyle="-", color=ORANGE, lw=1)); txt(a, 63, 27.5, "up to week 13", "#B9683A", 9.5, "left")
    arrow(a, (X0, 2.3), (88, 2.3), GREY, 1.2); txt(a, 88, .9, "time", GREY, 9.5, "right"); save(fig, S50, "s1-rolling-test")

    fig, a = canvas(10, 4.5); r = np.random.default_rng(4)
    def spark(x, y, w, h, c, k=None, n=26, s=None): q = np.random.default_rng(s); v = 5 + 2.2 * np.sin(np.arange(n) / n * 6.3 * q.uniform(.6, 2) + q.uniform(0, 6)) + q.normal(0, 1.1, n); v = (v - v.min()) / (v.max() - v.min()); a.plot(x + np.arange(n) / (n - 1) * w, y + v * h, color=c, lw=1.4)
    for x, h, fc, ec in ((1, "Exponential smoothing", "#F3F5F9", GREY), (34.5, "Gradient boosting", PALE, BLUE), (68, "Pretrained model", PALEO, ORANGE)): a.add_patch(FancyBboxPatch((x, 10.5), 31, 33.5, boxstyle="round,pad=0,rounding_size=1", fc=fc, ec=ec, lw=1.2)); head(a, x + 15.5, 41.7, h)
    spark(6, 31, 21, 5, NAVY, s=1); txt(a, 16.5, 29, "one product's own sales"); arrow(a, (16.5, 27.2), (16.5, 23.8)); box(a, 7.5, 18, 18, 5.5, "Weighted average", fc="white", ec=GREY, hs=10); arrow(a, (16.5, 17.8), (16.5, 14.8)); txt(a, 16.5, 13.2, "forecast of that product")
    for i in range(5): spark(37 + i * .9, 36.2 - i * 1.7, 14, 2.2, [BLUE, NAVY, BRIGHT, GREEN_D, BLUE][i], s=10 + i)
    txt(a, 45.5, 26.8, "all of the firm's\nproducts"); txt(a, 59, 33.2, "+ prices\n+ events\n+ last year"); arrow(a, (50, 24.6), (50, 23.8)); box(a, 38, 18, 24, 5.5, "One model, trained here", fc="white", ec=BLUE, hs=10); arrow(a, (50, 17.8), (50, 14.8)); txt(a, 50, 13.2, "forecasts of every product")
    for i in range(5): spark(70.5 + i * .7, 36.4 - i * 1.6, 11, 2, GREY, s=30 + i)
    txt(a, 77.5, 26.8, "other people's\ndata"); spark(86, 31, 10.5, 5, NAVY, s=1); txt(a, 91.3, 28.2, "one product's\nown sales"); arrow(a, (77.5, 24.6), (77.5, 23.8), GREY); arrow(a, (91.3, 26), (91.3, 23.8)); box(a, 71, 18, 25, 5.5, "Finished model, downloaded", fc="white", ec=ORANGE, hs=10); arrow(a, (83.5, 17.8), (83.5, 14.8)); txt(a, 83.5, 13.2, "forecast of that product")
    for x in (16.5, 50, 83.5): arrow(a, (x, 11.9), (x, 7.2), GREEN_D)
    box(a, 1, 1.5, 98, 5.5, "The plain average of the three forecasts had the lowest error for the next four weeks", fc=PALEG, ec=GREEN_D, hs=10.5); save(fig, S50, "s2-what-each-learns-from")

    fig, a = plt.subplots(figsize=(8.6, 3.5)); x = np.arange(0, 31); from math import lgamma, exp, log; k, m = 1.5, 9.; p = np.array([exp(lgamma(i + k) - lgamma(k) - lgamma(i + 1) + k * log(k / (k + m)) + i * log(m / (k + m))) for i in x]); c = p.cumsum(); med = int(np.searchsorted(c, .5))
    a.bar(x, p * 100, color="#A9CDE4", width=.82); a.axvline(med, color=GREY, lw=2, ls="--"); a.axvline(m, color=ORANGE, lw=2.2); t = p.max() * 100
    a.annotate(f"Median, {med}: half the weeks are\nbelow it. Default of the model.", (med, t * 1.12), (med - .5, t * 1.12), ha="right", va="center", color="#5B6680", fontsize=9.5); a.annotate(f"Mean, {m:.0f}: what has to be bought\nper week in the long run", (m, t * 1.12), (m + .6, t * 1.12), ha="left", va="center", color=ORANGE, fontsize=9.5); a.annotate("a few large weeks\npull the mean up", (22, .9), (22, 3.6), ha="center", color=INK, fontsize=9.5, arrowprops=dict(arrowstyle="-|>", color=INK, lw=1))
    a.set_xlim(-6.5, 30.6); a.set_xticks(range(0, 31, 5)); a.set_ylim(0, t * 1.28); a.set_xlabel("Units sold in a week"); a.set_ylabel("Share of weeks, %"); a.grid(axis="x", visible=False); save(fig, S50, "s3-mean-and-median"); print("median", med, "mean", m)

# ================================================================ Issue 51: inventory
def f51():
    fig, a = canvas(10, 3.3); y, h = 14, 11
    for x, t, b, fc, ec in ((1, "Forecast", "sales of the\nnext weeks", PALE, BLUE), (21.5, "Ordering rule", "adds a\nsafety stock", PALEO, ORANGE), (42, "Order", "arrives after\nthe lead time", "#F3F5F9", GREY), (62.5, "Shelf", "meets the\nreal sales", "#F3F5F9", GREY), (83, "Yearly cost", "stock held +\nmargin lost", PALEG, GREEN_D)): box(a, x, y, 16, h, t, b, fc, ec)
    for x in (17.3, 37.8, 58.3, 78.8): arrow(a, (x, y + h / 2), (x + 3.4, y + h / 2))
    arrow(a, (70.5, 13.6), (9, 13.6), GREY, 1.4, -.13, "--"); txt(a, 40, 6.6, "each week's sales feed the next forecast", "#5B6680"); txt(a, 9, 29.3, "from a 13-week\naverage to AI", BLUE); txt(a, 29.5, 29.3, "three rules\ntested", ORANGE); txt(a, 50, 29.3, "one, two or\nten weeks", "#5B6680"); txt(a, 70.5, 29.3, "3,000 products,\n52 real weeks", "#5B6680"); txt(a, 91, 29.3, "in dollars", GREEN_D); save(fig, S51, "s1-from-forecast-to-cost")

    # one product with invented sales: weekly review, orders arrive two weeks later
    d = [10, 12, 8, 11, 14, 9, 10, 13, 7]; S = 42; f = 30; on = 34.; pipe = [6., 0.]; T, Y, P, TP = [0], [on], [], []; fig, a = plt.subplots(figsize=(9.4, 4)); hand = []
    pipe = [8.]                                                    # one order already under way, due at the end of week 1
    for w, q in enumerate(d):
        pos = on + sum(pipe); o = S - pos; TP += [w, w]; P += [pos, S]; pipe.append(o); T.append(w + 1); on -= q; Y.append(on); TP.append(w + 1); P.append(S - q); on += pipe.pop(0); T.append(w + 1); Y.append(on)
    a.axhspan(0, S - f, color=PALEO, lw=0); a.plot(TP, P, color=GREY, lw=1.6, ls="--", label="On the shelf and on order"); a.plot(T[:-1], Y[:-1], color=BLUE, lw=2.4, label="On the shelf"); a.axhline(S, color=ORANGE, lw=1.6)
    txt(a, 9.12, S, "level S", ORANGE, 10, "left"); txt(a, 9.12, (S - f) / 2, "safety\nstock, kσ", ORANGE, 10, "left"); txt(a, 9.12, S - f + 15, "forecast\nof three\nweeks, F", BLUE, 10, "left"); a.annotate("", (9.06, S), (9.06, S - f), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.2), annotation_clip=False)
    a.annotate("", (5, 46.5), (3, 46.5), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.3)); txt(a, 4, 48.7, "lead time, two weeks", NAVY); a.annotate("", (6, 46.5), (5, 46.5), arrowprops=dict(arrowstyle="<->", color=GREEN_D, lw=1.3)); txt(a, 5.1, 48.7, "and one week to the next arrival", GREEN_D, ha="left"); [a.plot([v, v], [S, 47.5], color=LIGHT, lw=1, zorder=0) for v in (3, 5, 6)]
    print("51 stock", [round(v, 1) for v in Y], "pos", [round(v, 1) for v in P][:8]); a.set_xlim(0, 9); a.set_ylim(0, 51); a.set_xticks(range(10)); a.set_xlabel("Week"); a.set_ylabel("Units"); a.grid(axis="x", visible=False); a.legend(loc="upper center", bbox_to_anchor=(.5, -.16), ncol=2); save(fig, S51, "s2-the-order-cycle")

    r = np.random.default_rng(3); n = 30; st = 20 + r.normal(0, 1, n); er = r.gamma(2.2, 1, n); st = (st - st.mean()) / st.std() * 2 + 20; er = (er - er.mean()) / er.std() * 12 + 20; er = np.maximum(er, 0); er *= 20 / er.mean()
    fig, ax = plt.subplots(1, 3, figsize=(10, 3.5), gridspec_kw=dict(width_ratios=[1, 1, 1.25], wspace=.28)); k = 2.1; sg = [st.std() * 3 ** .5, er.std() * 3 ** .5]; print("51 sigma", sg, er.min())
    for q, v, t, c in ((ax[0], st, "Steady seller", BLUE), (ax[1], er, "Erratic seller", ORANGE)): q.bar(range(1, n + 1), v, color=c, width=.75); q.axhline(20, color=NAVY, lw=1.2, ls="--"); q.set_ylim(0, 60); q.set_title(t); q.set_xlabel("Week"); q.set_xticks([1, 10, 20, 30]); q.grid(axis="x", visible=False)
    ax[0].set_ylabel("Units sold"); ax[0].text(1, 31, "same average, 20 a week", color=NAVY, fontsize=9.5); q = ax[2]; c = (k * sg[0] + k * sg[1]) / 2
    for i, (u, v) in enumerate(((c, k * sg[0]), (c, k * sg[1]))): q.bar(i - .19, u, .36, color="#C3CBD8", label="Weeks of cover" if i == 0 else None); q.bar(i + .19, v, .36, color=[BLUE, ORANGE][i]); txt(q, i - .19, u + 1.6, f"{u:.0f}", "#5B6680", 9.5, va="bottom"); txt(q, i + .19, v + 1.6, f"{v:.0f}", INK, 9.5, va="bottom")
    q.set_xticks([0, 1], ["Steady", "Erratic"]); q.set_title("Safety stock, units"); q.set_ylim(0, 60); q.grid(axis="x", visible=False); txt(q, -.42, 56, "grey: weeks of cover\ncolour: from its own spread", INK, 9.5, "left", "top"); save(fig, S51, "s3-two-rules-two-products"); print("51 safety", c, k * sg[0], k * sg[1])

# ================================================================ Issue 52: routing
def f52():
    r = np.random.default_rng(21); dep = np.array([50., 46.]); C = [(20, 72), (30, 40), (52, 84), (78, 74), (84, 38), (56, 14), (26, 14)]; P = np.array([np.clip(np.array(C[i % 7]) + r.normal(0, 7.5, 2), 4, 96) for i in range(24)]); n = len(P); D = lambda a, b: np.hypot(*(a - b)); L = lambda t: sum(D(p, q) for p, q in zip([dep] + [P[i] for i in t], [P[i] for i in t] + [dep])) if t else 0
    ang = np.arctan2(*(P - dep).T[::-1]); o = np.argsort(ang); terr = min(([list(np.roll(o, -s)[j * 8:j * 8 + 8]) for j in range(3)] for s in range(8)), key=lambda T: -sum(D(P[t].mean(0), dep) for t in T))
    def nn(t):
        t = list(t); p = dep; out = []
        while t: j = min(t, key=lambda i: D(P[i], p)); out.append(j); t.remove(j); p = P[j]
        return out
    def opt(t):
        t = list(t); go = True
        while go:
            go = False
            for i in range(len(t)):
                for j in range(i + 1, len(t)):
                    u = t[:i] + t[i:j + 1][::-1] + t[j + 1:]
                    if L(u) < L(t) - 1e-9: t = u; go = True
            for i in range(len(t)):
                for j in range(len(t)):
                    u = t[:i] + t[i + 1:]; u.insert(j, t[i])
                    if L(u) < L(t) - 1e-9: t = u; go = True; break
        return t
    A = [nn(t) for t in terr]; B = [opt(t) for t in A]; best = None
    for s in range(300):                                     # any stop on any truck, at most ten stops each: random starts and moves between trucks
        q = np.random.default_rng(s); th = np.sort(q.uniform(-np.pi, np.pi, 3)); g = [[] for _ in range(3)]
        for i in range(n): g[int(np.searchsorted(th, ang[i])) % 3].append(i)
        if max(map(len, g)) > 10: continue
        g = [opt(t) for t in g]; go = True
        while go:
            go = False
            for x in range(3):
                for i in list(g[x]):
                    for y in range(3):
                        if y == x or len(g[y]) >= 10: continue
                        u = [v for v in g[x] if v != i]
                        for j in range(len(g[y]) + 1):
                            w = g[y][:j] + [i] + g[y][j:]
                            if L(u) + L(w) < L(g[x]) + L(g[y]) - 1e-9: g[x], g[y] = opt(u), opt(w); go = True; break
                        if go: break
                    if go: break
                if go: break
        z = sum(map(L, g))
        if best is None or z < best[0]: best = (z, g)
    T = [sum(map(L, q)) for q in (A, B)] + [best[0]]; print("52 lengths", [round(100 * t / T[1]) for t in T], [len(t) for t in best[1]]); home = {i: j for j, t in enumerate(terr) for i in t}
    m = min(__import__("itertools").permutations(range(3)), key=lambda p: sum(home[i] != p[j] for j, t in enumerate(best[1]) for i in t)); G = [None] * 3
    for j, t in enumerate(best[1]): G[m[j]] = t
    print("moved", sum(home[i] != j for j, t in enumerate(G) for i in t)); fig, ax = plt.subplots(1, 3, figsize=(10.2, 3.9), gridspec_kw=dict(wspace=.06)); cc = [BLUE, ORANGE, GREEN_D]
    for q, R, t, s in ((ax[0], A, "Next-nearest stop", "each driver in his own area"), (ax[1], B, "Careful dispatcher", "same areas, better order"), (ax[2], G, "Solver, any truck", "stops may change drivers")):
        for j, u in enumerate(R): w = np.array([dep] + [P[i] for i in u] + [dep]); q.plot(*w.T, color=cc[j], lw=1.8, zorder=1)
        for i in range(n): q.scatter(*P[i], s=30, color=cc[home[i]], zorder=3, edgecolor="white", lw=.8)
        q.add_patch(Rectangle(dep - 2.6, 5.2, 5.2, fc=NAVY, ec="white", zorder=4)); q.set_aspect("equal"); q.set_xlim(0, 100); q.set_ylim(0, 100); q.set_xticks([]); q.set_yticks([]); q.grid(False); q.set_title(t); q.set_xlabel(s, color=INK); [q.spines[k].set_visible(True) for k in q.spines]; [q.spines[k].set_color(LIGHT) for k in q.spines]
    save(fig, S52, "s1-three-ways-to-plan")

    fig, a = canvas(10, 4.1); K = (("Flat", "15 minutes a stop"), ("Rule of thumb", "by type of customer"), ("Learned averages", "from 60 days of records"), ("Machine learning", "adds the order's size"), ("Truth", "what no firm has")); W = ("Next-nearest stop", "Careful dispatcher", "Always five trucks", "Solver in territories", "Solver, any truck")
    head(a, 14, 39, "What the plan knows"); head(a, 45, 39, "Who makes the plan"); head(a, 81.5, 39, "How it is judged")
    for i in range(5):
        y = 30.3 - i * 6.9; a.add_patch(FancyBboxPatch((1, y), 26, 5.8, boxstyle="round,pad=0,rounding_size=.7", fc=PALE, ec=BLUE, lw=1.1)); txt(a, 14, y + 4, K[i][0], NAVY, 10, fontweight="600"); txt(a, 14, y + 1.75, K[i][1], INK, 9); box(a, 35, y, 20, 5.8, W[i], fc=PALEO, ec=ORANGE, hs=10)
    arrow(a, (28.3, 19.4), (33.7, 19.4)); txt(a, 31, 22.4, "times\n+ 0, 15\nor 30%", NAVY, 9); a.texts[-1].set_y(24.2); arrow(a, (56.3, 19.4), (62, 19.4)); txt(a, 59, 21.4, "routes", NAVY, 9)
    box(a, 63.5, 22, 35.5, 14, "Drive each day's plan 40 times", "random stop times, random travel times,\nmorning and afternoon traffic;\nthe same luck for every plan", "#F3F5F9", GREY); arrow(a, (73, 21.6), (73, 14.6)); arrow(a, (90, 21.6), (90, 14.6)); box(a, 63.5, 2.7, 17, 11.5, "Cost per stop", "hours, km\nand trucks", PALEG, GREEN_D); box(a, 82, 2.7, 17, 11.5, "Stops late", "after the\nwindow closed", PALEG, GREEN_D); save(fig, S52, "s2-plan-then-drive")

    # one route of four stops, invented times. Planned with 15 minutes a stop and driven once; then planned with the right times plus 15%, which visits stop 3 before stop 2. Minutes after 8:00
    real = {1: 15, 2: 35, 3: 25, 4: 30}; win = {1: 90, 2: 150, 3: 95, 4: 190}; hop = {(0, 1): 20, (1, 2): 15, (2, 3): 20, (3, 4): 15, (1, 3): 20, (3, 2): 20, (2, 4): 18}
    def run(o, k=1, flat=None):
        t = 0; out = []; p = 0
        for i in o: ar = t + k * hop[p, i]; en = ar + (flat or k * real[i]); out.append((i, t, ar, en)); t = en; p = i
        return out
    fig, a = plt.subplots(figsize=(10, 4.2)); rows = (("Plan with 15 minutes\nfor every stop", run([1, 2, 3, 4], flat=15), 3, 1), ("the same plan,\nas driven", run([1, 2, 3, 4]), 2, 0), ("Plan with right times\nplus 15%", run([1, 3, 2, 4], 1.15), .8, 1), ("the same plan,\nas driven", run([1, 3, 2, 4]), -.2, 0)); print("52 gantt", rows)
    for lab, R, y, plan in rows:
        for i, s0, ar, en in R:
            late = ar > win[i]; a.plot([s0, ar], [y, y], color=GREY, lw=2, zorder=1); a.add_patch(Rectangle((ar, y - .28), en - ar, .56, fc="#C8442B" if late else ("#CFE3F0" if plan else BLUE), ec=BLUE if plan else "none", lw=1.2, zorder=2)); txt(a, (ar + en) / 2, y, str(i), NAVY if plan else "white", 10, fontweight="600", zorder=3)
    a.plot([win[3]] * 2, [-.6, 3.55], color="#C8442B", lw=1.4, ls="--"); txt(a, win[3], 3.75, "stop 3 closes", "#C8442B", 9.5); a.set_yticks([r[2] for r in rows], [r[0] for r in rows]); a.set_ylim(-.65, 3.95); a.set_xlim(0, 214); a.set_xticks(range(0, 211, 30), ["8:00", "8:30", "9:00", "9:30", "10:00", "10:30", "11:00", "11:30"]); a.grid(axis="y", visible=False); a.spines["left"].set_visible(False); a.tick_params(axis="y", length=0); save(fig, S52, "s3-how-a-delay-travels")

# ================================================================ Issue 53: variety
def f53():
    fig, a = canvas(10, 4.2); x0 = 2.5; head(a, 24, 40, "60 variants: 4 sizes × 5 finishes × 3 tops"); ideal = (1, 2, 1); gone = {(1, 2, 1), (0, 4, 0), (3, 4, 0), (3, 0, 2), (0, 3, 2), (3, 3, 2), (0, 1, 1), (2, 4, 2)}
    for t in range(3):
        X = x0 + t * 15.5; txt(a, X + 6, 36.6, f"Top {'ABC'[t]}", NAVY, 10, fontweight="600")
        for i in range(4):
            for j in range(5):
                d = abs(i - ideal[0]) * 1.1 + (j != ideal[1]) * .6 + (t != ideal[2]) * .75; c = plt.matplotlib.colors.to_rgb(BLUE); al = max(0, 1 - d / 2.6); fc = tuple(1 - (1 - v) * (.08 + .8 * al) for v in c); X1, Y1 = X + i * 3.1, 30.4 - j * 4.1
                a.add_patch(Rectangle((X1, Y1), 2.8, 3.7, fc=fc if (i, j, t) != ideal else "white", ec=ORANGE if (i, j, t) == ideal else "white", lw=2.4 if (i, j, t) == ideal else .6, zorder=3 if (i, j, t) == ideal else 1))
        txt(a, X + 6, 12, "size", INK, 9)
    txt(a, 1, 24, "finish", INK, 9, rotation=90); a.add_patch(Rectangle((3, 5.9), 2.4, 2.4, fc="white", ec=ORANGE, lw=2)); txt(a, 6.4, 7.1, "asked for, not offered", INK, 9.5, "left")
    for i, v in enumerate((.88, .55, .25, .08)): a.add_patch(Rectangle((3 + i * 2.6, 2), 2.4, 2.4, fc=tuple(1 - (1 - z) * v for z in plt.matplotlib.colors.to_rgb(BLUE)), ec="none"))
    txt(a, 14.2, 3.2, "the darker, the better a substitute for this customer", INK, 9.5, "left")
    box(a, 58, 31.5, 38, 7.5, "Is the variant asked for on offer?", fc=PALE, ec=BLUE); box(a, 58, 18.5, 38, 8, "Is the best one left still\nbetter than buying elsewhere?", fc=PALE, ec=BLUE); box(a, 54, 3.5, 13, 9, "Buys it", "or buys\nelsewhere", PALEG, GREEN_D); box(a, 69.5, 3.5, 13, 9, "Switches", "sale kept", PALEG, GREEN_D); box(a, 85, 3.5, 13, 9, "Leaves", "sale lost", PALEO, ORANGE)
    arrow(a, (77, 31.2), (77, 26.9)); txt(a, 78.3, 29, "no", NAVY, 10, "left"); a.plot([58, 55.5, 55.5], [35.2, 35.2, 15], color=NAVY, lw=1.6); arrow(a, (55.5, 15), (55.5, 12.9)); txt(a, 54.4, 25, "yes", NAVY, 10, "right"); arrow(a, (76, 18.2), (76, 12.9)); txt(a, 75, 15.6, "yes", NAVY, 10, "right"); arrow(a, (91.5, 18.2), (91.5, 12.9)); txt(a, 92.6, 15.6, "no", NAVY, 10, "left"); save(fig, S53, "s1-a-missing-variant")

    h, k = 175., 240.; b = lambda d: (2 * k * h * d) ** .5; s = lambda d: 1.645 * (d * 4 / 52) ** .5 * 1.2 * h; DD = (200, 50, 25, 10); fig, a = plt.subplots(figsize=(9.2, 3.9)); z = np.zeros(4); x = np.arange(4)
    for lab, v, c in (("Changeovers and batch stock", [b(d) / d for d in DD], BLUE), ("Safety stock", [s(d) / d for d in DD], "#8FC3E2"), ("Upkeep", [1500 / d for d in DD], ORANGE)): a.bar(x, v, .56, bottom=z, color=c, label=lab); z += np.array(v)
    for i, v in enumerate(z): txt(a, i, v + 5, f"C${v:.0f}", NAVY, 10.5, va="bottom", fontweight="600")
    a.axhline(225, color=NAVY, lw=1.4, ls="--"); txt(a, -.42, 231, "half of the C$450 margin: a variant above this line is dropped by the one-line rule", NAVY, 9.5, "left", "bottom"); a.set_xticks(x, [f"{d} units a year" for d in DD]); a.set_ylabel("Own cost per unit sold, C$"); a.set_ylim(0, 300); a.grid(axis="x", visible=False); a.legend(loc="upper left", bbox_to_anchor=(0, .76)); save(fig, S53, "s2-cost-per-unit-by-volume"); print("53 cost", z)

    fig, a = canvas(10, 4.4); box(a, 1, 15, 17, 15, "Quote records", "asked for,\non offer,\nbought or lost", PALE, BLUE)
    for y, t1, b1, t2, b2, ec, fc in ((31.5, "Units sold of each", "what most firms look at", "A rule in a spreadsheet", "80% cut, average cost, own costs", GREY, "#F3F5F9"), (17, "Who switched, how far", "when a variant was missing", "One rate, or a model of distance", "rate also used in the rule", ORANGE, PALEO), (2.5, "What was bought and lost", "out of what was on offer", "A model of customer choice", "one segment or five", BLUE, PALE)): box(a, 26, y, 24, 10.5, t1, b1, "white", ec, 10, 9.5); box(a, 56, y, 25, 10.5, t2, b2, fc, ec, 10, 9.5); arrow(a, (50.4, y + 5.2), (55.6, y + 5.2)); arrow(a, (18.4, 22.5), (25.6, y + 5.2)); arrow(a, (81.4, y + 5.2), (86.6, 22.5))
    box(a, 87, 13, 12, 19, "Range", "scored\nagainst the\nbest range,\nwhich knows\nthe customers", PALEG, GREEN_D, 10.5, 9); txt(a, 68.5, 15.3, "+ computer search", "#5B6680", 9); txt(a, 68.5, .9, "+ computer search", "#5B6680", 9); save(fig, S53, "s3-from-quotes-to-a-range")

# ================================================================ Issue 54: bracket
def f54():
    H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "proc", "models", "bracket")); import fea
    d = (200., 140., 75., 22., 15., 12.); fig, a = plt.subplots(figsize=(9.4, 4.7)); o = np.array(fea.outline(d)); a.add_patch(Polygon(o, closed=True, fc="#DCE9F3", ec=NAVY, lw=1.8)); yp = fea.lower(fea.XP, *d[:3]) / 2
    a.add_patch(Rectangle((-22, -225), 20, 250, fc="#C3CBD8", ec="none")); a.plot([-1, -1], [o[:, 1].min(), 0], color=ORANGE, lw=5, solid_capstyle="butt"); a.text(-12, -100, "column", rotation=90, ha="center", va="center", color=NAVY, fontsize=10); a.annotate("weld", (0, -178), (26, -219), color=ORANGE, fontsize=10, arrowprops=dict(arrowstyle="-", color=ORANGE, lw=1))
    hs = fea.holes(d); [a.add_patch(Circle(h[:2], h[2], fc="white", ec=NAVY, lw=1.5)) for h in hs]; a.add_patch(Circle((fea.XP, yp), 12, fc=NAVY, ec=NAVY)); ar = lambda p, q, c=BLUE: a.annotate("", p, q, arrowprops=dict(arrowstyle="<|-|>", color=c, lw=1.3, shrinkA=0, shrinkB=0, mutation_scale=9)); lb = lambda x, y, s, c=BLUE, **k: a.text(x, y, s, color=c, fontsize=10, **k)
    ar((14, 0), (14, fea.lower(14, *d[:3]))); lb(18, -30, "1 depth at the weld", va="center"); ar((150, 0), (150, -140)); lb(153, -152, "2 depth at mid-reach", va="top"); ar((300 + 12, 0), (300 + 12, -75)); lb(318, -37, "3 depth\nat the tip", va="center"); [a.plot([300, 316], [v, v], color=BLUE, lw=.8) for v in (0, -75)]
    for h, s, p in ((hs[0], "4 radius", (h0x := hs[0][0] - 4, hs[0][1] - 48)), (hs[1], "5 radius", (hs[1][0] + 2, hs[1][1] - 34))): a.annotate("", (h[0] + h[2] * .71, h[1] + h[2] * .71), (h[0], h[1]), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.3, shrinkA=0, shrinkB=0)); lb(h[0], h[1] - h[2] - 5, s, ha="center", va="top")
    a.annotate("", (fea.XP, yp - 95), (fea.XP, yp - 16), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2.6)); lb(fea.XP + 8, yp - 80, "load, 12 kN\non the pin", ORANGE, va="center"); ar((0, 22), (300, 22), GREY); a.text(150, 27, "300 mm", ha="center", va="bottom", color="#5B6680", fontsize=10)
    a.add_patch(Rectangle((425, -200), 12, 200, fc="#DCE9F3", ec=NAVY, lw=1.6)); a.text(431, 27, "side view", ha="center", va="bottom", color="#5B6680", fontsize=10); a.annotate("", (425, -209), (411, -209), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.3)); a.annotate("", (437, -209), (451, -209), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.3)); lb(431, -216, "6 thickness", ha="center", va="top")
    a.set_xlim(-30, 475); a.set_ylim(-236, 48); a.set_aspect("equal"); a.axis("off"); save(fig, S54, "s1-the-bracket")

    fig, a = canvas(10, 4.5)
    for x, t, s, fc, ec in ((1, "One dimension at a time", "no model", "#F3F5F9", GREY), (34.5, "Model once", "a model, one check", PALEO, ORANGE), (68, "Guided search", "a model that keeps learning", PALE, BLUE)): a.add_patch(FancyBboxPatch((x, 1), 31, 43, boxstyle="round,pad=0,rounding_size=1", fc=fc, ec=ec, lw=1.2)); head(a, x + 15.5, 41.5, t); txt(a, x + 15.5, 38.8, s, "#5B6680", 9.5)
    def step(x, y, t, ec, w=22, h=5.6, fc="white"): box(a, x - w / 2, y, w, h, t, fc=fc, ec=ec, hs=9.5)
    x = 16.5; step(x, 30, "Current design", GREY); arrow(a, (x, 29.8), (x, 26.5)); step(x, 20.7, "Change one dimension", GREY); arrow(a, (x, 20.5), (x, 17.2)); step(x, 11.4, "Simulate", NAVY, fc="#D6DEEA"); a.plot([x + 11.2, x + 13.4, x + 13.4], [14.2, 14.2, 32.8], color=NAVY, lw=1.6); arrow(a, (x + 13.4, 32.8), (x + 11.3, 32.8)); txt(a, x, 6.8, "keep the change if it passes;\nstop when nothing helps", INK, 9.5)
    x = 50; step(x, 30, "Simulate a spread of designs", NAVY, 26, fc="#D6DEEA"); arrow(a, (x, 29.8), (x, 26.5)); step(x, 20.7, "Fit a model", ORANGE, 26); arrow(a, (x, 20.5), (x, 17.2)); step(x, 11.4, "Ask it for the lightest design", ORANGE, 26); arrow(a, (x, 11.2), (x, 7.9)); step(x, 2.1, "Simulate once: does it pass?", NAVY, 26, fc="#D6DEEA")
    x = 82.5; step(x, 30, "Simulate a few designs", NAVY, 24, fc="#D6DEEA"); arrow(a, (x, 29.8), (x, 26.5)); step(x, 20.7, "Fit a model", BLUE, 24); arrow(a, (x, 20.5), (x, 17.2)); step(x, 11.4, "Pick the most useful next run", BLUE, 24); a.plot([x + 12.2, x + 14.2, x + 14.2], [14.2, 14.2, 32.8], color=NAVY, lw=1.6); arrow(a, (x + 14.2, 32.8), (x + 12.3, 32.8)); txt(a, x, 6.8, "until the runs are used up;\neach surprise corrects the model", INK, 9.5); save(fig, S54, "s2-three-ways-to-search")

    # invented curve: load on a design as a share of its limit; a smooth model through six runs
    X = np.linspace(0, 10, 400); xs = np.array([.5, 2.1, 3.7, 7.3, 8.6, 9.7]); ys = np.array([127, 110, 97, 98, 109, 121.]); K = lambda p, q: 900 * np.exp(-.5 * ((p[:, None] - q[None]) / 2.1) ** 2); g = 110 + K(X, xs) @ np.linalg.solve(K(xs, xs) + 1e-2 * np.eye(6), ys - 110); h = np.zeros(400)
    for p, q, v in zip(xs[:-1], xs[1:], (-3, -4, 21, -3, 2)): k = (X > p) & (X < q); h[k] = v * np.sin(np.pi * (X[k] - p) / (q - p)) ** 2
    tr = g + h; f = lambda x: np.interp(x, X, tr); j = g.argmin(); print("54 curve", X[j], g[j], tr[j])
    fig, a = plt.subplots(figsize=(9.2, 4)); a.axhline(100, color=NAVY, lw=1.2, ls="--"); a.plot(X, f(X), color=GREY, lw=2.2, label="Truth, unknown to the search"); a.plot(X, g, color=ORANGE, lw=2.4, label="What the model believes"); a.scatter(xs, ys, s=48, color=NAVY, zorder=5, label="Simulated designs"); a.plot([X[j]] * 2, [g[j], f(X[j])], color="#C8442B", lw=1.6, ls=":")
    a.scatter([X[j]], [g[j]], s=70, color="white", edgecolor=ORANGE, lw=2.2, zorder=6); a.scatter([X[j]], [f(X[j])], s=70, color="#C8442B", zorder=6); a.annotate("promised", (X[j], g[j]), (X[j] + .3, g[j] - 2.2), color=ORANGE, fontsize=10, va="center"); a.annotate("found by the check", (X[j], f(X[j])), (X[j] - .1, f(X[j]) + 6), color="#C8442B", fontsize=10, ha="center"); a.set_xticks([]); a.set_xlabel("Possible designs of the same weight"); a.set_ylabel("Load on the part, % of the limit"); a.text(10, 101, "limit", color=NAVY, ha="right", va="bottom", fontsize=9.5); a.legend(loc="lower left"); a.set_xlim(0, 10); a.set_ylim(80, 135); save(fig, S54, "s3-where-the-model-is-hopeful")

    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.1), gridspec_kw=dict(wspace=.08)); u = np.linspace(0, 1, 60)
    for q, y, t, c in ((ax[0], 0 * u, "Pin held on both sides", BLUE), (ax[1], .30 * u ** 1.8, "Pin free to move sideways", "#C8442B")):
        q.add_patch(Rectangle((-.13, -.3), .12, .6, fc="#C3CBD8", ec="none")); q.text(-.07, 0, "column", rotation=90, ha="center", va="center", color=NAVY, fontsize=9.5)
        if t.endswith("sideways"): q.plot(u, 0 * u, color=GREY, lw=1.4, ls="--")
        n = np.array([-np.gradient(y, u), np.ones(60)]); n /= np.hypot(*n); w = .017; q.add_patch(Polygon(np.r_[np.c_[u + n[0] * w, y + n[1] * w], np.c_[u - n[0] * w, y - n[1] * w][::-1]], closed=True, fc="#DCE9F3", ec=c, lw=1.6)); q.set_title(t); q.set_xlim(-.16, 1.2); q.set_ylim(-.34, .42); q.set_aspect("equal"); q.axis("off")
    q = ax[0]; [q.add_patch(Rectangle((.8, s), .22, .045, fc=NAVY, ec="none")) for s in (.03, -.075)]; q.plot([.9, .9], [-.13, .13], color=ORANGE, lw=5, solid_capstyle="butt"); q.annotate("fork", (.98, .07), (1.06, .17), color=NAVY, fontsize=10, arrowprops=dict(arrowstyle="-", color=NAVY, lw=1)); q.text(.9, -.2, "pin", color=ORANGE, ha="center", fontsize=10); q.text(.42, -.27, "stays flat", ha="center", color=INK, fontsize=10)
    q = ax[1]; i = 54; q.plot([u[i] - .06, u[i] + .06], [y[i] + .115, y[i] - .115], color=ORANGE, lw=5, solid_capstyle="butt"); q.annotate("", (1.09, .30), (1.09, 0), arrowprops=dict(arrowstyle="-|>", color="#C8442B", lw=1.8)); q.text(.5, -.27, "folds sideways under the load", ha="center", color=INK, fontsize=10); save(fig, S54, "s4-held-and-free")

for n, f in ((50, f50), (51, f51), (52, f52), (53, f53), (54, f54)):
    if len(sys.argv) < 2 or sys.argv[1] == str(n): f()
