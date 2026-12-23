"""The series' example shop and its one payback model (the model of journal Vol. 105, Issue 3, Eq. 6, in Canadian dollars)."""
SHOP = dict(people=45, city="Vancouver", trade="metal fabricator (cutting, bending, welding, machining, finishing)", shifts=2, hours_per_shift=8, days=250, wage=40.0)
HOURS = SHOP["shifts"] * SHOP["hours_per_shift"] * SHOP["days"]            # 4,000 scheduled hours a year
def net(hours, avail, wage, intervention, running):
    """Yearly net benefit: hours x availability x labour cost x (1 - share of a person's time spent helping) - running cost."""
    return hours * avail * wage * (1 - intervention) - running
def payback(invest, *a):
    b = net(*a); return None if b <= 0 else invest / b
def task(p, n): return p ** n                                              # chance an n-step task finishes, per-step success p
def trials(p0): return 3 / p0                                              # rule of three: failure-free cycles for 95% confidence
