"""Run a list of flow cases end to end (case, mesh, steady SRF; if the steady solution does not settle within the cap,
transient SRFPimpleFoam and a time average). Resumable: finished steps are skipped.
Usage: python3 flowqueue.py <spec> [<spec> ...]   spec = vessel:rpm:mu:model:level   (rpm 'auto' for scale-up)"""
import json, os, sys
import case as CS, mesh as MS, run as RN, pimple as PM


def name_of(v, rpm, mu, model, lev):
    import geom
    r = geom.speed_rpm(v) if rpm == "auto" else float(rpm)
    return f"{v}_{int(round(r))}rpm_{int(round(mu*1000))}cP_{model}_{lev}"


def do(spec, cap=6000):
    # scale-up and quench vessels (from session 3): steady cap 3000, then 4 + 4 revolutions (cost); lab cases as before
    lab = spec.startswith("lab")
    if not lab: cap = 3000
    v, rpm, mu, model, lev = spec.split(":"); mu = float(mu)
    nm = name_of(v, rpm, mu, model, lev); c = os.path.join("cases", nm)
    if not os.path.exists(os.path.join(c, "meta.json")): CS.make(v, rpm, mu, model, lev)
    if not os.path.exists(os.path.join(c, "constant", "polyMesh", "owner")) or "anchor" not in open(os.path.join(c, "constant", "polyMesh", "boundary")).read():
        MS.run(c)
    st = RN.run(c, max_wall=1e9, cap=cap)
    res = dict(case=nm, steady_converged=bool(st.get("done")), iters=st.get("iters"), error=st.get("error"))
    if not st.get("done") and not st.get("error"):
        pr = PM.run(c, 8 if lab else 4, 8 if lab else 4, max_wall=1e9); res["transient"] = pr
    json.dump(res, open(os.path.join(c, "flow_status.json"), "w"), indent=1)
    print(json.dumps(res), flush=True)


if __name__ == "__main__":
    for s in sys.argv[1:]: do(s)
