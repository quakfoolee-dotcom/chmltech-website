"""Shared helpers for course source files in content/courses/src/."""
import json
import os
from collections import Counter


def step(title, minutes, body, takeaways, apply, q, opts, a, why):
    return dict(title=title, minutes=minutes, body=" ".join(body.split("\n")).strip(), takeaways=takeaways, apply=apply,
                check=dict(q=q, opts=opts, a=a, why=why))


def E(q, opts, a, why):
    return dict(q=q, opts=opts, a=a, why=why)


def balance_checks(course):
    """Move each knowledge check's correct option so answers cycle evenly through positions 0-3."""
    i = 0
    for m in course["modules"]:
        for st in m["steps"]:
            ch = st["check"]
            if len(ch["opts"]) == 4:
                correct = ch["opts"].pop(ch["a"])
                t = i % 4
                ch["opts"].insert(t, correct)
                ch["a"] = t
            i += 1


def balance_exam(course):
    """Move each exam question's correct option so answers cycle evenly through positions 0-3."""
    for i, q in enumerate(course["exam"]):
        if len(q["opts"]) == 4:
            correct = q["opts"].pop(q["a"])
            t = (i * 3 + 1) % 4
            q["opts"].insert(t, correct)
            q["a"] = t


def shuffle_keys(course, seed):
    """Place each correct option at a seeded-random position, with positions used equally often (V5.151).
    Replaces the fixed cycles of balance_checks/balance_exam, which learners could spot."""
    import random
    rnd = random.Random(seed)
    qs = [st["check"] for m in course["modules"] for st in m["steps"]] + list(course["exam"])
    qs = [q for q in qs if len(q["opts"]) == 4]
    slots = [i % 4 for i in range(len(qs))]
    rnd.shuffle(slots)
    for q, t in zip(qs, slots):
        correct = q["opts"].pop(q["a"])
        q["opts"].insert(t, correct)
        q["a"] = t


def check_lengths(course, slack=12):
    """Fail the build if any correct option is clearly longer than every distractor (a give-away)."""
    bad = []
    items = [("check " + st["title"], st["check"]) for m in course["modules"] for st in m["steps"]] + \
            [("exam " + q["q"][:50], q) for q in course["exam"]]
    for where, q in items:
        others = [len(o) for i, o in enumerate(q["opts"]) if i != q["a"]]
        if len(q["opts"][q["a"]]) > max(others) + slack:
            bad.append(where)
    assert not bad, "correct option is the longest by a clear margin in: " + "; ".join(bad)
    longest = sum(1 for _, q in items if len(q["opts"][q["a"]]) >= max(len(o) for o in q["opts"]))
    assert longest <= 0.4 * len(items), f"correct option is the longest in {longest} of {len(items)} questions"


def link_courses(course):
    """In the last lesson ("where to go next"), turn the bold name of each other Chmltech course into a link (V5.170)."""
    import html
    import re
    cdir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    last = course["modules"][-1]["steps"][-1]
    for f in sorted(os.listdir(cdir)):
        if not f.endswith(".json") or f == "finder.json":
            continue
        d = json.load(open(os.path.join(cdir, f), encoding="utf-8"))
        if d["id"] == course["id"]:
            continue
        t = re.escape(html.escape(d["title"], quote=False))
        last["body"] = re.sub(r"<strong>(%s)(:?)</strong>" % t, r'<strong><a href="../challenge-page/%s">\1</a>\2</strong>' % d["id"], last["body"])


def write(course, name, src_file, balance=False, balance_ex=False, lengths=False, shuffle_seed=None, links=False):
    if links:
        link_courses(course)
    if lengths:
        check_lengths(course)
    if balance:
        balance_checks(course)
    if balance_ex:
        balance_exam(course)
    if shuffle_seed is not None:
        shuffle_keys(course, shuffle_seed)
    here = os.path.dirname(os.path.abspath(src_file))
    out = os.path.join(os.path.dirname(here), name + ".json")
    json.dump(course, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    n = sum(len(m["steps"]) for m in course["modules"])
    print(name, "lessons", n, "exam", len(course["exam"]), dict(sorted(Counter(q["a"] for q in course["exam"]).items())),
          "checks", dict(sorted(Counter(s["check"]["a"] for m in course["modules"] for s in m["steps"]).items())),
          "minutes", sum(s["minutes"] for m in course["modules"] for s in m["steps"]))
