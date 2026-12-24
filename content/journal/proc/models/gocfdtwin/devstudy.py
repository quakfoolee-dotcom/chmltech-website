"""Model development: which compartment construction reproduces the CFD truth? Open-loop runs with the TRUE heat,
coolant and flow of each development batch (D1-D3, never scored), compared with the truth's z24 zone means.
Rule (set before D1 and D3 were run): the twin uses the construction with the lowest mean hottest-zone RMS error over
D1-D3, among those with at most 300 zones (filter cost). -> study_dev.json"""
import json, os, sys
import structcheck as SC, twin as TW

CANDS = [  # label, transport, option, cr, cz, lag
    ("zones24_flux_gross", "flux", "gross", 1, 1, None), ("zones24_flux_net", "flux", "net", 1, 1, None),
    ("zones24_tracer_1.5s", "tracer", None, 1, 1, 1.5), ("zones24_tracer_4.5s", "tracer", None, 1, 1, 4.5),
    ("bands32_tracer_1.5s", "band", None, 1, 1, 1.5),
    ("rings560_net", "native", "net", 1, 1, None), ("rings560_gross", "native", "gross", 1, 1, None),
    ("rings560_phys", "native", "phys", 1, 1, None), ("rings280_phys", "native", "phys", 2, 1, None),
    ("rings280z_phys", "native", "phys", 1, 2, None), ("rings140_phys", "native", "phys", 2, 2, None),
    ("rings70_phys", "native", "phys", 2, 4, None),
]
NZONES = {"zones24": 24, "bands32": 32, "rings560": 560, "rings280": 280, "rings280z": 280, "rings140": 140, "rings70": 70}

if __name__ == "__main__":
    batches = sys.argv[1:] or ["D1", "D2", "D3"]
    path = "study_dev.json"; R = json.load(open(path)) if os.path.exists(path) else {}
    for lab, tr_, opt, cr, cz, lag in CANDS:
        for b in batches:
            k = f"{lab}|{b}"
            if k in R or not os.path.exists(f"truth/{b}.npz"): continue
            SC._C.clear(); SC.TRANSPORT = tr_; SC.LAG = lag; SC.EXCH = opt; SC.CR, SC.CZ = cr, cz
            r = SC.run(b, "z24"); r = {kk: v for kk, v in r.items() if not kk.startswith("zones")}
            r.update(label=lab, batch=b, n_zones=NZONES[lab.split("_")[0]]); R[k] = r
            json.dump(R, open(path, "w"), indent=1); print(lab, b, round(r["rms_hot"], 2), flush=True)
