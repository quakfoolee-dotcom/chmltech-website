"""Smart manufacturing AI value map: readiness, priority and sensitivity (V2, Dec 14 2026).
Chmltech Online Journal, Vol. 106, Issue 41 (draft number). Python 3, standard library only.

Usage:
  python3 valuemap_V2.py                      # score the three profiles in valuemap_inputs_V2.json, write results_V2.json
  python3 valuemap_V2.py my_inputs.json       # score your own inputs (same format; add your firm as a profile)
  python3 valuemap_V2.py --quick              # skip the sensitivity runs

Method (Section 4 of the paper):
  shortfall  s_d = max(0, req_d - cap_d)       for d in H, A (in the use case's data domain), S, O, K (firm-wide)
  readiness  R   = 5 - sum_d w_d s_d / sum_d w_d                (1 = far from ready, 5 = nothing missing)
  blocked        = any s_d >= 3                                 (a foundation project comes first)
  priority   P   = sqrt(V * R)  for unblocked use cases         (V = value at stake, 1-5)
  zones: Start here (V >= 4, R >= 4, not blocked), Build foundations first (V >= 4, otherwise),
         Ready, lower value (V <= 3, R >= 4, not blocked), Not now (V <= 3, otherwise)
Sensitivity: random weights (Dirichlet), random +/-1 changes to the judged scores, and one-weight sweeps.
"""
import json, math, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIMS = ["H", "A", "S", "O", "K"]
DATA_DIMS = ("H", "A")
SEED, N = 20261213, 4000
V_HI, R_HI, BLOCK = 4, 4.0, 3


def caps(profile, domain):
    c = profile["cap"]
    return {"H": c[domain]["H"], "A": c[domain]["A"], "S": c["S"], "O": c["O"], "K": c["K"]}


def score(uc, profile, w, value=None):
    c = caps(profile, uc["domain"])
    s = {d: max(0, uc["req"][d] - c[d]) for d in DIMS}
    R = 5 - sum(w[d] * s[d] for d in DIMS) / sum(w.values())
    V = (value or profile["value"])[uc["id"]]
    blocked = max(s.values()) >= BLOCK
    ready = (R >= R_HI) and not blocked
    zone = ("Start here" if ready else "Build foundations first") if V >= V_HI else ("Ready, lower value" if ready else "Not now")
    return dict(id=uc["id"], V=V, R=round(R, 3), shortfall=s, blocked=blocked, zone=zone,
                P=None if blocked else round(math.sqrt(V * R), 3))


def rank(ucs, profile, w, value=None):
    rows = [score(u, profile, w, value) for u in ucs]
    live = [r for r in rows if not r["blocked"]]
    live.sort(key=lambda r: (-r["P"], -r["V"], -r["R"], int(r["id"][1:])))
    return rows, [r["id"] for r in live]


def dirichlet(rng, alpha):
    g = {d: rng.gammavariate(a, 1.0) for d, a in alpha.items()}
    t = sum(g.values())
    return {d: g[d] / t for d in g}


def jitter(rng, x, p=0.15):
    u = rng.random()
    return max(1, min(5, x + (1 if u < p else -1 if u < 2 * p else 0)))


def noisy(rng, ucs, prof, req=True, firm=True):
    """Each judged score moves by +1 with probability 0.15 and by -1 with probability 0.15, independently (kept within 1-5).
    req: the use cases' requirements (common to all firms); firm: the firm's capabilities and value scores."""
    u2 = [dict(u, req={d: jitter(rng, v) for d, v in u["req"].items()}) for u in ucs] if req else ucs
    if firm:
        cap = {k: ({d: jitter(rng, v) for d, v in x.items()} if isinstance(x, dict) else jitter(rng, x)) for k, x in prof["cap"].items()}
        val = {k: jitter(rng, v) for k, v in prof["value"].items()}
        return u2, dict(prof, cap=cap), val
    return u2, prof, None


def sensitivity(ucs, prof, w0, rng):
    out = {}
    scen = {"weights_moderate": "Dirichlet weights, concentration 20 x base",
            "weights_wide": "Dirichlet weights, all concentrations 1 (any weighting)",
            "scores_noise": "Base weights; every judged score moved by +/-1 (probability 0.15 each way)",
            "req_noise": "Base weights; only the use cases' requirement scores moved",
            "firm_noise": "Base weights; only the firm's capability and value scores moved",
            "combined": "Wide weights and score noise together"}
    base_rows, base = rank(ucs, prof, w0)
    P0 = {r["id"]: r["P"] for r in base_rows}
    leaders = {u for u in base if abs(P0[u] - P0[base[0]]) < 1e-9}
    start = {r["id"] for r in base_rows if r["zone"] == "Start here"}
    pos0 = {u: i for i, u in enumerate(base)}
    for key in scen:
        first, top3_hits, in_start, shift, lead_hits, ties = {}, 0, 0, {u: 0.0 for u in base}, 0, 0
        for _ in range(N):
            w = w0
            if key in ("weights_moderate",): w = dirichlet(rng, {d: 20 * w0[d] for d in DIMS})
            if key in ("weights_wide", "combined"): w = dirichlet(rng, {d: 1.0 for d in DIMS})
            u2, p2, val = (ucs, prof, None)
            if key in ("scores_noise", "combined"): u2, p2, val = noisy(rng, ucs, prof)
            if key == "req_noise": u2, p2, val = noisy(rng, ucs, prof, req=True, firm=False)
            if key == "firm_noise": u2, p2, val = noisy(rng, ucs, prof, req=False, firm=True)
            rows2, order = rank(u2, p2, w, val)
            f = order[0] if order else "none"
            first[f] = first.get(f, 0) + 1
            top3_hits += bool(order) and base[0] in order[:3]
            in_start += f in start
            lead_hits += f in leaders
            if len(order) > 1:
                Pm = {r["id"]: r["P"] for r in rows2}; ties += abs(Pm[order[0]] - Pm[order[1]]) < 1e-9
            pos = {u: i for i, u in enumerate(order)}
            for u in base: shift[u] += abs(pos.get(u, len(base)) - pos0[u])   # a use case that drops out counts as last
        out[key] = dict(description=scen[key], first={k: round(v / N, 4) for k, v in sorted(first.items(), key=lambda x: -x[1])},
                        base_first_kept=round(first.get(base[0], 0) / N, 4), base_first_in_top3=round(top3_hits / N, 4),
                        first_in_start_zone=round(in_start / N, 4),
                        first_among_base_leaders=round(lead_hits / N, 4), base_leaders=sorted(leaders, key=lambda x: int(x[1:])),
                        first_place_tied=round(ties / N, 4),
                        mean_rank_shift={u: round(v / N, 3) for u, v in shift.items()})
    return out


def sweeps(ucs, prof, w0):
    """Raise or lower one weight from 0 to 0.6 (others rescaled in proportion); record where the first choice changes."""
    res = {}
    for d in DIMS:
        pts, last = [], None
        for i in range(61):
            wd = i / 100
            rest = sum(w0[k] for k in DIMS if k != d)
            w = {k: (wd if k == d else w0[k] * (1 - wd) / rest) for k in DIMS}
            _, order = rank(ucs, prof, w)
            f = order[0] if order else "none"
            if f != last: pts.append([wd, f]); last = f
        res[d] = pts
    return res


def main(argv):
    quick = "--quick" in argv
    args = [a for a in argv if not a.startswith("--")]
    path = args[0] if args else os.path.join(HERE, "valuemap_inputs_V2.json")
    if not os.path.exists(path):
        sys.exit(f"Inputs file not found: {path}\nDownload the model package (it holds valuemap_inputs_V2.json) or pass your own inputs file.")
    inp = json.load(open(path, encoding="utf-8"))
    ucs, w0 = inp["use_cases"], inp["base_weights"]
    names = {u["id"]: u["name"] for u in ucs}
    rng = random.Random(SEED)
    results = dict(version="V2", inputs=os.path.basename(path), seed=SEED, runs_per_scenario=N, profiles=[])
    for prof in inp["profiles"]:
        rows, order = rank(ucs, prof, w0)
        vmax = max(r["V"] for r in rows)
        value_pick = [r["id"] for r in rows if r["V"] == vmax]
        rmax = max(r["R"] for r in rows)
        P0 = {r["id"]: r["P"] for r in rows}
        leaders = [u for u in order if abs(P0[u] - P0[order[0]]) < 1e-9]
        pr = dict(id=prof["id"], name=prof["name"], rows=rows, order=order, leaders=leaders,
                  value_only_picks=value_pick, value_only_blocked=[i for i in value_pick if next(r for r in rows if r["id"] == i)["blocked"]],
                  readiness_only_picks=[r["id"] for r in rows if r["R"] == rmax and not r["blocked"]],
                  blocked=[r["id"] for r in rows if r["blocked"]],
                  zones={z: [r["id"] for r in rows if r["zone"] == z] for z in ("Start here", "Build foundations first", "Ready, lower value", "Not now")})
        if not quick:
            pr["sensitivity"] = sensitivity(ucs, prof, w0, rng)
            pr["sweeps"] = sweeps(ucs, prof, w0)
        results["profiles"].append(pr)
        print(f"\n{prof['id']} {prof['name']}")
        print(f"  {'Use case':40s}  V    R   blocked  P     zone")
        for r in sorted(rows, key=lambda r: (r["P"] is None, -(r["P"] or 0))):
            print(f"  {r['id']:4s} {names[r['id']]:35s}  {r['V']}  {r['R']:.2f}  {'yes' if r['blocked'] else '   '}     {r['P'] if r['P'] else '  - '}  {r['zone']}")
        print("  First three:", ", ".join(f"{i} {names[i]}" for i in order[:3]) + ("   (tie for first: " + " = ".join(leaders) + ")" if len(leaders) > 1 else ""))
        print("  Highest value alone:", ", ".join(value_pick), "(blocked: " + (", ".join(pr["value_only_blocked"]) or "none") + ")")
        if not quick:
            for k, s in pr["sensitivity"].items():
                print(f"  {k:17s} first choice kept {100 * s['base_first_kept']:.0f}%, in top three {100 * s['base_first_in_top3']:.0f}%, "
                      f"first choice from the Start here set {100 * s['first_in_start_zone']:.0f}%, among base leaders {100 * s['first_among_base_leaders']:.0f}%, tied {100 * s['first_place_tied']:.0f}%, "
                      f"mean rank shift {sum(s['mean_rank_shift'].values()) / len(s['mean_rank_shift']):.2f} places")
    if len(args) == 0 and not quick:
        json.dump(results, open(os.path.join(HERE, "results_V2.json"), "w", encoding="utf-8"), indent=1)
        print("\nwrote results_V2.json")


if __name__ == "__main__":
    main(sys.argv[1:])
