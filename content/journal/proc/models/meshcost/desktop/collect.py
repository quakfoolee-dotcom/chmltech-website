"""Collect the small result files of the desktop runs into desktop_results.zip, to send back (Issue 31).
No meshes or solved fields are included. Also prints a short summary and the machine it ran on.
Usage: python3 collect.py"""
import glob, json, os, platform, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WANT = {"../meshcost/cases/gw640": "gw640", "../meshcost/cases/lu640": "lu640", "../meshcost/cases/hp_L4": "hp_L4", "../stirred/cases/pbt_xfine": "pbt_xfine"}
FILES = ("case.json", "run.json", "post.json", "status.json", "monitor.json", "thermal_time.json", "post_out.json", "log.checkMesh")


def cpu_name():
    try:
        for line in open("/proc/cpuinfo"):
            if line.startswith("model name"): return line.split(":", 1)[1].strip()
    except OSError: pass
    return platform.processor() or platform.machine()


info = dict(machine=cpu_name(), cores=os.cpu_count(), python=platform.python_version(), system=platform.platform())
with zipfile.ZipFile(os.path.join(HERE, "desktop_results.zip"), "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("machine.json", json.dumps(info, indent=1))
    for rel, nm in WANT.items():
        d = os.path.normpath(os.path.join(HERE, rel))
        if not os.path.isdir(d): continue
        for f in FILES:
            if os.path.exists(os.path.join(d, f)): z.write(os.path.join(d, f), f"{nm}/{f}")
        for f in sorted(glob.glob(os.path.join(d, "log.*")))[-2:]:
            z.write(f, f"{nm}/{os.path.basename(f)}")
        print(nm, "collected")
    if os.path.exists(os.path.join(HERE, "desktop.log")): z.write(os.path.join(HERE, "desktop.log"), "desktop.log")
print("wrote", os.path.join(HERE, "desktop_results.zip"), "on", info["machine"])
