"""Export the twin's ring models (100 L at 40 and 20 rpm) and a demonstration signal file for the appendix script.
-> twin_models.npz, demo_signals_<batch>.csv.  Usage: python3 -I export_twin.py"""
import numpy as np
import twin as TW, evaluate as EV, plant as PL

Ms = EV.models("ring2x1", "v100"); Mt = EV.target("z24", "v100"); Vagg = TW.agg_volumes(Mt["flow"])
out = {}
for rpm, M in Ms.items():
    W = TW.overlap(Mt["zid"], Mt["n"], M["zid"], M["n"], Vagg)
    p = f"r{rpm}_"
    out.update({p + "At": M["At"], p + "V": M["V"], p + "UAw": M["UAw"], p + "U": np.array(M["U"]), p + "fz": M["fz"],
                p + "W24": W, p + "pz": np.array(TW.probe_zone(M, EV.MAIN_PROBE)), p + "dt": np.array(M["tau_lag"])})
F = Ms[40]["flow"]; g = F["g"]
out.update(rpms=np.array(sorted(Ms)), Mj=np.array(Ms[40]["Mj"]), mccp=np.array(Ms[40]["mccp"]), rho=np.array(PL.RHO), cp=np.array(PL.CP),
           dH=np.array(PL.DH), tau=np.array(60.0), tau_probe=np.array(TW.TAU_PROBE),
           r_edges=np.r_[0, 0.5 * (F["rc"][1:] + F["rc"][:-1]), g["R"]][::2] / g["T"],
           z_edges=np.r_[0, 0.5 * (F["zc"][1:] + F["zc"][:-1]), g["H"]] / g["H"], probe=np.array(EV.MAIN_PROBE, float))
np.savez_compressed("twin_models.npz", **out)
for b in ("F2", "S1"):
    tr = EV.load_truth(b); yp, yj = EV.sensors(tr, EV.MAIN_PROBE, seed=0)
    with open(f"demo_signals_{b}.csv", "w") as f:
        f.write("t_s,probe_C,jacket_in_C,jacket_out_C,feed_mol_per_s,rpm\n")
        for k in range(len(tr["t"])):
            f.write(f"{tr['t'][k]:.3f},{yp[k]:.4f},{tr['Tin'][k]:.3f},{yj[k]:.4f},{tr['F'][k]:.6e},{tr['rpm'][k]:.3f}\n")
print("ok")
