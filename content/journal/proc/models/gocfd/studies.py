"""Energy studies on the solved flow fields -> results_*.json (resumable: each result is cached in studies/).
  lab   : hot spot after one 1 g KMnO4 addition in the 1.2 L calorimeter-like vessel (Lakhe et al. 2020 recipe)
  scale : hot-spot excess per unit feed rate in 10, 100, 1000 L vessels; safe feed rates with the lumped balance
  check : one full feed run in CFD to test the decomposition T_max = T_mean + excess(F)
  quench: pouring the oxidized acid mixture into chilled water in the scale-up vessels
Usage: python3 studies.py lab|scale|check|quench"""
import glob, json, os, sys, hashlib
import numpy as np
import energy as E, props as P, heat as HT, geom

os.makedirs("studies", exist_ok=True)
RHO = geom.RHO; CP = float(P.cp(0.96)); K = P.K_ACID
KMNO4_PER_L = 9.0 / 0.255                         # g per litre of slurry (Lakhe: 9 g in ~255 mL)
DH_FEED = P.DH_SOL_WITH_GRAPHITE + 9e3            # J/mol: heat of solution with graphite + reaction heat at 10 C (Lakhe Table 5)
DH_FEED_LOW = P.DH_SOL_ACID_ONLY                  # acid-only value (the step that matched Le 2023)
T0, TJ_LAB, TJ_SCALE = 10.0, 10.0, 5.0
TAUS = (10.0, 60.0, 300.0)
SCALE_TAUS = (10.0, 60.0)                         # tau = 300 s only in the lab cases (cost); excess falls with tau


def flowcase(v, rpm, mu, model, lev="medium"):
    import flowqueue as FQ
    c = os.path.join("cases", FQ.name_of(v, rpm, mu, model, lev))
    avg = os.path.join(c, "avg") if os.path.exists(os.path.join(c, "avg", "phi_mean.npy")) else None
    st = json.load(open(os.path.join(c, "flow_status.json"))) if os.path.exists(os.path.join(c, "flow_status.json")) else {}
    if not (st.get("steady_converged") or avg): return None, None
    return c, avg


def cached(key, fn):
    p = os.path.join("studies", hashlib.md5(key.encode()).hexdigest()[:12] + ".json")
    if os.path.exists(p): return json.load(open(p))
    r = fn(); r["key"] = key; json.dump(r, open(p, "w"), indent=1); return r


def hotspot(c, avg, tau, F, tend, Uw, Tj, label, snap_dt=0.0):
    G = E.build(c, avg_dir=avg); g = G["g"]; z = E.feed_zone(g)
    pref = os.path.join("studies", label)
    r = E.run(G, pref, 0, tend=tend, Tj=Tj, T0=T0, Uw=Uw, rho=RHO, cp=CP, k_mol=K, dH=DH_FEED, tau=tau,
              feed_rate=F, t_on=0, t_off=tend, zone=z, ts_dt=max(tend / 400, 0.05), snap_dt=snap_dt)
    ts = r["ts"]; ex = ts["T_max"] - ts["T_mean"]
    n = len(ex); tail = ex[int(0.8 * n):]
    return dict(case=c, averaged_flow=bool(avg), tau=tau, F=F, tend=tend, dt=r["dt"], Uw=Uw,
                excess_end=float(tail.mean()), excess_max=float(ex.max()), excess_tail_spread=float(tail.max() - tail.min()),
                T_mean_end=float(ts["T_mean"][-1]), T_max_end=float(ts["T_max"][-1]),
                where_max=[float(ts["r_max"][-1]), float(ts["th_max"][-1]), float(ts["z_max"][-1])],
                flux_div=G["div_rel"], grid=[G["NR"], G["NT"], G["NZ"]],
                series=dict(t=ts["t"][::4].round(3).tolist(), T_mean=ts["T_mean"][::4].round(4).tolist(), T_max=ts["T_max"][::4].round(4).tolist()))


def lab():
    out = []
    n_step = 1.0 / (P.M_KMNO4 * 1000)               # mol in 1 g
    combos = [(mu, rpm, "medium") for mu in (0.05, 0.2) for rpm in (100, 150, 200)]
    combos += [(0.2, 200, "coarse"), (0.2, 200, "fine"), (10.0, 200, "medium")]      # mesh study; very late-stage paste
    for mu, rpm, lev in combos:
            c, avg = flowcase("lab", rpm, mu, "laminar", lev)
            if not c: print("missing flow", rpm, mu); continue
            U = HT.U_overall("lab", rpm, mu)[0]
            for tau in (TAUS if lev == "medium" and mu < 1 else (10.0, 60.0)):
                # one 1 g addition over 5 s, followed for 5 tau (>= 60 s)
                tend = min(max(5 * tau, 60.0), 180.0)
                key = f"lab|{c}|{tau}|v2"
                def fn(c=c, avg=avg, tau=tau, tend=tend, U=U, rpm=rpm, mu=mu, lev=lev):
                    G = E.build(c, avg_dir=avg); z = E.feed_zone(G["g"])
                    r = E.run(G, os.path.join("studies", f"lab_{os.path.basename(c)}_{int(tau)}"), 0, tend=tend, Tj=TJ_LAB, T0=T0,
                              Uw=U, rho=RHO, cp=CP, k_mol=K, dH=DH_FEED, tau=tau, feed_rate=n_step / 5.0, t_on=0, t_off=5.0,
                              zone=z, ts_dt=0.25)
                    ts = r["ts"]; ex = ts["T_max"] - ts["T_mean"]
                    return dict(case=c, rpm=rpm, mu=mu, level=lev, tau=tau, U=U, averaged_flow=bool(avg), dt=r["dt"],
                                excess_peak=float(ex.max()), t_excess_peak=float(ts["t"][int(np.argmax(ex))]),
                                Tmax_peak=float(ts["T_max"].max()), Tmean_peak=float(ts["T_mean"].max()),
                                mean_rise_adiabatic=float(n_step * DH_FEED / (RHO * CP * G["V"].sum())),
                                series=dict(t=ts["t"][::2].tolist(), T_mean=ts["T_mean"][::2].round(4).tolist(), T_max=ts["T_max"][::2].round(4).tolist()))
                out.append(cached(key, fn)); print(out[-1]["rpm"], mu, tau, round(out[-1]["excess_peak"], 3), flush=True)
    json.dump(out, open("results_lab.json", "w"), indent=1)


SCALE_FLOWS = [("v10", 0.2, "laminar"), ("v10", 0.05, "sst"), ("v100", 0.2, "sst"), ("v100", 0.05, "sst"),
               ("v1000", 0.2, "sst"), ("v1000", 0.05, "sst"),
               ("v10", 0.05, "laminar"), ("v100", 0.05, "sst", "coarse"), ("v1000", 10.0, "laminar")]   # model spread, mesh, late paste


LAB_CONT = [(200, 0.2), (100, 0.2)]


def scale():
    out = []
    g = geom.vessel("lab"); n_lab = 9.0 / (P.M_KMNO4 * 1000)
    for rpm, mu in LAB_CONT:
        c, avg = flowcase("lab", rpm, mu, "laminar")
        if not c: continue
        U = HT.U_overall("lab", rpm, mu)[0]; F_ref = n_lab / 1800.0; tau = 60.0; tend = 240.0
        key = f"labcont|{c}|{tau}|v1"
        r = cached(key, lambda c=c, avg=avg, U=U: hotspot(c, avg, 60.0, F_ref, 240.0, U, TJ_LAB, f"lc_{os.path.basename(c)}", snap_dt=30.0))
        r.update(vessel="lab", mu=mu, model="laminar", level="medium", rpm=rpm, U=U, n_total=n_lab, F_ref=F_ref, excess_per_F=r["excess_end"] / F_ref)
        r["safe"] = {}; out.append(r); print("lab", rpm, mu, round(r["excess_end"], 4), flush=True)
    for spec in SCALE_FLOWS:
        v, mu, model = spec[:3]; lev = spec[3] if len(spec) > 3 else "medium"
        c, avg = flowcase(v, "auto", mu, model, lev)
        if not c: print("missing flow", v, mu, model); continue
        g = geom.vessel(v); rpm = geom.speed_rpm(v)
        U = HT.U_overall(v, rpm, mu)[0]
        n_total = KMNO4_PER_L * g["V"] * 1000 / (P.M_KMNO4 * 1000)
        F_ref = n_total / 1800.0
        rev = 60 / rpm
        extra = len(spec) > 3 or model == "laminar" and mu < 0.1 or mu > 1      # spread / mesh / paste cases: tau = 10 s only
        taus = (10.0,) if extra else SCALE_TAUS
        for tau in taus:
            tend = max(4 * tau, 20 * rev)
            key = f"scale|{c}|{tau}|v2"
            r = cached(key, lambda c=c, avg=avg, tau=tau, tend=tend, U=U: hotspot(c, avg, tau, F_ref, tend, U, TJ_SCALE, f"sc_{os.path.basename(c)}_{int(tau)}", snap_dt=tend / 8))
            r.update(vessel=v, mu=mu, model=model, level=lev, rpm=rpm, U=U, n_total=n_total, F_ref=F_ref, excess_per_F=r["excess_end"] / F_ref)
            m_cp = RHO * CP * g["V"]; UA = U * g["A_jacket"]
            r["safe"] = {}
            for lab_, dH in (("central", DH_FEED), ("low", DH_FEED_LOW)):
                epf = r["excess_per_F"] * dH / DH_FEED
                F_bal = HT.safe_feed_rate(m_cp, UA, n_total, dH, tau, T0, TJ_SCALE, P.T_SAFE, 0.0)
                F_cfd = HT.safe_feed_rate(m_cp, UA, n_total, dH, tau, T0, TJ_SCALE, P.T_SAFE, epf)
                r["safe"][lab_] = dict(dH=dH, F_balance=F_bal, F_with_hotspot=F_cfd,
                                       t_feed_balance_min=n_total / F_bal / 60 if F_bal else None,
                                       t_feed_hotspot_min=n_total / F_cfd / 60 if F_cfd else None,
                                       balance_overestimates_rate_by=F_bal / F_cfd if F_cfd else None)
            out.append(r); print(v, mu, model, tau, round(r["excess_end"], 3), r["safe"]["central"], flush=True)
    json.dump(out, open("results_scale.json", "w"), indent=1)


LOADINGS = (1.0, 3.0)        # x Lakhe's 35.3 g/L; 3x is close to the original Hummers ratio (3 g KMnO4 per 23 mL acid ~ 130 g/L)
T0S = (10.0, 30.0)           # start temperatures: Lakhe's 10 C, and a warm start near Le's 29 C bath
CHECK_CASES = ((1.0, 10.0), (3.0, 30.0))
CHECK_FLOWS = [("v10", 0.2, "laminar", 60.0), ("v100", 0.05, "sst", 60.0), ("v1000", 0.05, "sst", 60.0)]
CHECK_ONLY = {("v10", 3.0, 30.0), ("v100", 1.0, 10.0), ("v1000", 3.0, 30.0)}      # cost: one whole feed per vessel


def check():
    """Full feed of the whole charge at the predicted safe rate, in CFD: tests T_max = T_mean(lumped) + excess_per_F * F."""
    # B1 (red team): use the coefficient the paper publishes (results.json: fitted, extrapolated c), not the window-end value
    sc = json.load(open("results.json"))["scale"]; out = []
    onlyv = os.environ.get("CHECK_V", "").split(",") if os.environ.get("CHECK_V") else None
    for v, mu, model, tau in CHECK_FLOWS:
        if onlyv and v not in onlyv: continue
        ent = [e for e in sc if e["vessel"] == v and e["mu"] == mu and e["model"] == model and e["tau"] == tau and e.get("level", "medium") == "medium"]
        if not ent: print("no scale entry", v, mu, model, tau); continue
        e = ent[0]; c, avg = flowcase(v, "auto", mu, model); g = geom.vessel(v)
        m_cp = RHO * CP * g["V"]; UA = e["U"] * g["A_jacket"]
        for L, T0c in CHECK_CASES:
            if (v, L, T0c) not in CHECK_ONLY: continue
            n_total = e["n_total"] * L
            F = HT.safe_feed_rate(m_cp, UA, n_total, DH_FEED, tau, T0c, TJ_SCALE, P.T_SAFE, e["excess_per_F"])
            tf = n_total / F; tend = tf + 4 * tau
            _, Tm, Tm_peak, t_peak = HT.lumped_feed(m_cp, UA, n_total, F, DH_FEED, tau, T0c, TJ_SCALE)
            key = f"check|{c}|{tau}|{L}|{T0c}|v3|{e['excess_per_F']:.6g}"
            def fn(c=c, avg=avg, F=F, tf=tf, tend=tend, T0c=T0c, L=L):
                G = E.build(c, avg_dir=avg); z = E.feed_zone(G["g"])
                r = E.run(G, os.path.join("studies", f"chk_{os.path.basename(c)}_{int(L)}_{int(T0c)}"), 0, tend=tend, Tj=TJ_SCALE, T0=T0c,
                          Uw=e["U"], rho=RHO, cp=CP, k_mol=K, dH=DH_FEED, tau=tau, feed_rate=F, t_on=0, t_off=tf, zone=z,
                          ts_dt=max(tend / 600, 0.05))
                ts = r["ts"]
                return dict(dt=r["dt"], T_max_peak=float(ts["T_max"].max()), T_mean_peak=float(ts["T_mean"].max()),
                            t_Tmax_peak=float(ts["t"][int(np.argmax(ts["T_max"]))]),
                            series=dict(t=ts["t"][::3].round(2).tolist(), T_mean=ts["T_mean"][::3].round(3).tolist(), T_max=ts["T_max"][::3].round(3).tolist()))
            r = cached(key, fn)
            r.update(vessel=v, mu=mu, model=model, tau=tau, loading=L, T0=T0c, n_total=n_total, F=F, t_feed_s=tf,
                     lumped_T_mean_peak=Tm_peak, predicted_T_max=Tm_peak + e["excess_per_F"] * F, target=P.T_SAFE,
                     error_K=r["T_max_peak"] - (Tm_peak + e["excess_per_F"] * F))
            out.append(r); print(v, L, "F", F, "tf", round(tf), "pred", round(r["predicted_T_max"], 2), "cfd", round(r["T_max_peak"], 2), flush=True)
    if not onlyv: json.dump(out, open("results_check.json", "w"), indent=1)


QUENCH_FLOWS = ["v05", "v10", "v100", "v1000"]
Y_FINAL = 150 * 1.835 / (150 * 1.835 + 360.0)      # mass fraction of acid mixture after the quench (Le 2023: ~150 mL into 360 mL water)
POURS = {"v05": (1.5,), "v10": (2.0, 10.0), "v100": (5.0, 15.0, 30.0), "v1000": (10.0, 30.0, 60.0)}
FULL = {("v05", 1.5), ("v10", 2.0)}                 # whole pour simulated; other pours: a window at the pour rate
YY = np.linspace(0, 1, 2001); TQ = P.q_mix(YY); TQ[0] = 0.0; TC = P.cp(0.96 * YY)


def lumped_quench(m_water, m_acid, tpour, Ta, Tw, Tj, UA, tend, dt=0.5):
    """Well-mixed quench: acid mixture (cp of 96 % acid, at Ta) poured at a steady rate into water at Tw.
    Enthalpy relative to the pure liquids at 0 C: H = m (cp(y) T - q(y)). Returns t, T, y."""
    mdot = m_acid / tpour; t = np.arange(0, tend + dt, dt); T = np.empty_like(t); y = np.empty_like(t)
    ma, H, cpa = 0.0, m_water * TC[0] * Tw, float(P.cp(0.96))
    for i, ti in enumerate(t):
        m = m_water + ma; yi = ma / m
        Ti = (H / m + np.interp(yi, YY, TQ)) / np.interp(yi, YY, TC)
        T[i], y[i] = Ti, yi
        add = mdot * dt if ti < tpour else 0.0
        H += add * cpa * Ta - UA * (Ti - Tj) * dt; ma += add
    return t, T, y


def quench_conditions(v):
    g = geom.vessel(v); rpm = geom.speed_rpm(v)
    rho_mix = float(P.rho_dilute(Y_FINAL * 0.96, 300.0)); m_tot = rho_mix * g["V"]
    m_acid = Y_FINAL * m_tot; m_water = m_tot - m_acid
    if v == "v05":     # stand-in for Le's beaker: water and mixture near room temperature, no jacket, small loss to air
        Tw, Ta, Tj, U = 29.0, 31.0, 29.0, 10.0
    else:
        Tw, Ta, Tj = 5.0, 10.0, 5.0
        U = HT.U_overall(v, rpm, P.MU_QUENCHED, k=P.K_DILUTE, cp=float(P.cp(0.4)))[0]
    return dict(g=g, rpm=rpm, rho_mix=rho_mix, m_acid=m_acid, m_water=m_water, Tw=Tw, Ta=Ta, Tj=Tj, U=U, UA=U * g["A_jacket"])


def quench():
    out = []
    only = os.environ.get("QUENCH_ONLY", "").split(",") if os.environ.get("QUENCH_ONLY") else QUENCH_FLOWS
    for v in only:
        c, avg = flowcase(v, "auto", P.MU_QUENCHED, "sst")
        if not c: print("missing flow", v); continue
        q = quench_conditions(v); rev = 60 / q["rpm"]
        cw = q["m_water"] / q["g"]["V"]
        for tp in POURS[v]:
            tpour = tp * 60.0
            tend = tpour + 60.0 if (v, tp) in FULL else min(tpour, max(60.0, 20 * rev))
            key = f"quench|{c}|{tp}|{tend}|v2"
            def fn(c=c, avg=avg, tpour=tpour, tend=tend, q=q, cw=cw, v=v, tp=tp):
                G = E.build(c, avg_dir=avg); z = E.feed_zone(G["g"], 0.30, 0.03)
                pref = os.path.join("studies", f"q_{os.path.basename(c)}_{int(tpour)}")
                r = E.run(G, pref, 1, tend=tend, Tj=q["Tj"], T0=q["Tw"], Uw=q["U"], rho=q["rho_mix"], cp=float(P.cp(0.4)),
                          k_mol=P.K_DILUTE, feed_rate=q["m_acid"] / tpour, t_on=0, t_off=tpour, cw=cw, T_in=q["Ta"],
                          cp_in=float(P.cp(0.96)), zone=z, tables=(YY, TQ, TC), ts_dt=max(tend / 500, 0.1), hotT=100.0, acid_rich_y=0.6,
                          snap_dt=tend / 24 if (v, tp) in FULL else tend / 4)
                ts = r["ts"]; ex = ts["T_max"] - ts["T_mean"]; n = len(ex)
                tar = ts["T_max_acidrich"]; tar = tar[tar > -1e8]
                return dict(dt=r["dt"], T_mean_peak=float(ts["T_mean"].max()), T_max_peak=float(ts["T_max"].max()),
                            excess_tail=float(ex[int(0.5 * n):].mean()), excess_max=float(ex.max()),
                            hot_vol_frac_peak=float(ts["vol_frac_above_hot"].max()),
                            acidrich_above55_frac_peak=float(ts["vol_frac_acidrich_above_safe"].max()),
                            T_max_acidrich_peak=float(tar.max()) if len(tar) else None, y_end=float(ts["y_mean"][-1]),
                            series=dict(t=ts["t"][::5].round(2).tolist(), T_mean=ts["T_mean"][::5].round(3).tolist(),
                                        T_max=ts["T_max"][::5].round(3).tolist(), hot=ts["vol_frac_above_hot"][::5].tolist()))
            r = cached(key, fn)
            tl, Tl, yl = lumped_quench(q["m_water"], q["m_acid"], tpour, q["Ta"], q["Tw"], q["Tj"], q["UA"], tpour + 600)
            r.update(vessel=v, rpm=q["rpm"], pour_min=tp, full=(v, tp) in FULL, window_s=tend, U=q["U"], T_water=q["Tw"], T_acid=q["Ta"],
                     T_jacket=q["Tj"], m_acid=q["m_acid"], m_water=q["m_water"], pour_rate_kg_s=q["m_acid"] / tpour,
                     lumped_T_peak=float(Tl.max()), T_adiabatic_end=float(P.t_adiabatic_mix(Y_FINAL, q["Ta"], q["Tw"])),
                     excess_per_kgps=r["excess_tail"] / (q["m_acid"] / tpour))
            r["T_max_decomposed"] = r["lumped_T_peak"] + r["excess_tail"]
            out.append(r); print(v, tp, "lumped", round(r["lumped_T_peak"], 1), "cfd mean", round(r["T_mean_peak"], 1),
                                 "max", round(r["T_max_peak"], 1), "excess", round(r["excess_tail"], 2), flush=True)
    if not os.environ.get("QUENCH_ONLY"): json.dump(out, open("results_quench.json", "w"), indent=1)


if __name__ == "__main__":
    if sys.argv[1] in ("quench", "check") and os.path.exists("CORE1_TAKES_QUENCH") and os.environ.get("CORE1") != "1": sys.exit(0)
    dict(lab=lab, scale=scale, check=check, quench=quench)[sys.argv[1]]()
    sys.exit(0)
    globals()[sys.argv[1]]()
