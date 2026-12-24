"""The virtual-plant batches (CFD truth). Resumable: finished batches are cached in truth/<name>.npz.
Usage: python3 batches.py [name ...]   (no names: all, in the listed order)"""
import sys
import plant as PL

T_SWITCH = 600.0          # s: time at which a mid-batch fault starts


def feed(vessel, tf): return PL.n_total(vessel) / tf


def spec(name, vessel, flow0, mult0, tf, *, flow1=None, mult1=None, coolant1=1.0, post=600.0):
    F = feed(vessel, tf); tend = tf + post
    if flow1 is None and mult1 is None and coolant1 == 1.0:
        segs = [dict(t0=0, t1=tf, flow=flow0, feed_rate=F, mult=mult0, coolant=1.0),
                dict(t0=tf, t1=tend, flow=flow0, feed_rate=0.0, mult=mult0, coolant=1.0)]
    else:
        f1 = flow1 or flow0; m1 = mult1 if mult1 is not None else mult0
        segs = [dict(t0=0, t1=T_SWITCH, flow=flow0, feed_rate=F, mult=mult0, coolant=1.0),
                dict(t0=T_SWITCH, t1=tf, flow=f1, feed_rate=F, mult=m1, coolant=coolant1),
                dict(t0=tf, t1=tend, flow=f1, feed_rate=0.0, mult=m1, coolant=coolant1)]
    return dict(name=name, vessel=vessel, tf=tf, tend=tend, segments=segs, Tin=5.0, T0=10.0, tau=60.0)


A, B, S = "v100_40rpm_50cP", "v100_40rpm_200cP", "v100_20rpm_200cP"
BATCHES = [
    spec("N0", "v100", A, 1.0, 1800),                                   # nominal
    spec("H1", "v100", A, 3.78, 1800),                                  # heat x3.78 (Le-implied, low)
    spec("H2", "v100", A, 6.16, 1800),                                  # heat x6.16
    spec("H3", "v100", A, 11.11, 1800),                                 # heat x11.11
    spec("F1", "v100", A, 3.78, 900),                                   # faster feed, x3.78
    spec("F2", "v100", A, 6.16, 900),                                   # faster feed, x6.16
    spec("HS", "v100", A, 1.0, 1800, mult1=6.16),                       # heat steps x1 -> x6.16 at 600 s
    spec("C1", "v100", A, 3.78, 1800, coolant1=0.0),                    # coolant lost at 600 s
    spec("M1", "v100", A, 6.16, 1800, flow1=B),                         # slurry thickens 50 -> 200 cP at 600 s
    spec("S1", "v100", B, 6.16, 1800, flow1=S),                         # stirrer slows 40 -> 20 rpm at 600 s (200 cP)
    # model-development batches (used only to choose how the compartment model is built; never scored)
    spec("D1", "v100", A, 6.16, 1200, post=300),
    spec("D2", "v100", S, 3.78, 900, post=300),
    spec("D3", "v100", B, 3.78, 900, post=300),
    spec("N0_10", "v10", "v10_86rpm_50cP", 1.0, 1800),                  # 10 L checks
    spec("F2_10", "v10", "v10_86rpm_50cP", 6.16, 900),
]
BY_NAME = {b["name"]: b for b in BATCHES}

if __name__ == "__main__":
    names = sys.argv[1:] or [b["name"] for b in BATCHES]
    for n in names:
        p = PL.run_batch(BY_NAME[n], "truth"); print("done", n, p, flush=True)
