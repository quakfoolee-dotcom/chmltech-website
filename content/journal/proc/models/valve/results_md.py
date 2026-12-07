"""Write RESULTS.md: every number the valve paper quotes, with its value and where it comes from, then every solver run
(Chmltech Online Journal, Vol. 106, Issue 34). The paper source (content/journal/proc/paper_v106_i34.py) fills its text
from results.json through named placeholders; SRC in that file names the results.json path or formula of each."""
import importlib.util, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, "..", "..", "paper_v106_i34.py"))


def main():
    sp = importlib.util.spec_from_file_location("p32", PAPER); P = importlib.util.module_from_spec(sp); sp.loader.exec_module(P)
    R = json.load(open(os.path.join(HERE, "results.json")))
    L = ["# Results of the valve cavitation study (Vol. 106, Issue 34)", "",
         "Every number the paper quotes, as filled into its text from `results.json` (written by `summarise.py`).", "",
         "| Placeholder | Value | Source |", "|---|---|---|"]
    for k in sorted(P.V):
        L.append(f"| `{k}` | {P.V[k]} | {P.SRC.get(k, 'derived in paper_v106_i34.py from results.json')} |")
    L += ["", "## Solver runs", "", "| Run | Cells | Converged / finished | Iterations or flow time | CPU (min) | Skipped solves |", "|---|---|---|---|---|---|"]
    def conv(m, name):
        if m["converged"]: return "yes"
        if name == "trim_full_f": return "no (still drifting at 8,000; drift extrapolated)"
        return "no (mean of the last 2,000 iterations)"
    for blk, pre in ((R["orifice"]["meshes"], "orifice_"), (R.get("orifice_dev", {}).get("meshes", {}), "orificedev_"),
                     (R["trim"]["full"]["meshes"], "trim_full_"),
                     (R["trim"]["half"]["meshes"], "trim_half_"), (R["trim"]["quarter"]["meshes"], "trim_quarter_")):
        for lv, m in blk.items():
            L.append(f"| {pre}{lv} | {m['cells']:,} | {conv(m, pre + lv)} | {int(m['iterations']):,} | {m['cpu_s'] / 60:.1f} | {sum(m['zero_iteration_solves'].values())} |")
    sc = R["trim"]["full"].get("scheme_check")
    if sc:
        L.append(f"| trim_full_c_upw (cavitating runs' schemes) | {sc['cells']:,} | {'yes' if sc['converged'] else 'no (mean of the last 2,000 iterations)'} | {int(sc['iterations']):,} | {sc['cpu_s'] / 60:.1f} | {sum(sc['zero_iteration_solves'].values())} |")
    for blk in (R["orifice"]["cav"], R["trim"]["full"]["cav"], R["trim"]["full"].get("cav_ll", {"points": []})):
        for p in blk["points"]:
            L.append(f"| {p['name']} | {(R['orifice'] if 'orifice' in p['name'] else R['trim']['full'])['meshes']['c']['cells']:,} (coarse) | yes | {p['t_end']} s | {p['cpu_s'] / 60:.1f} | {sum(p['zero_iteration_solves'].values())} |")
    open(os.path.join(HERE, "RESULTS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
