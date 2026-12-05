"""Throughput of the engine inside a browser (headless Chromium via Playwright), on the live figure's grids.
For each grid the engine runs a cylinder at Re 100 for a warm-up, then for a fixed wall time; the result is million
node updates per second (Mnups) and the time steps one 60 Hz frame could hold with a 9 ms budget (the live figure's).
Writes out/browser_perf.json. Usage: python3 browser_perf.py   (needs: pip install playwright; playwright install chromium)
Headless Chromium on a shared server is a lower bound for a laptop or phone browser; it says nothing about drawing time."""
import json, os, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ENGINE = HERE / "cfd-lbm.js" if (HERE / "cfd-lbm.js").exists() else HERE.parents[4] / "assets" / "js" / "cfd-lbm.js"
GRIDS = [("Compare all view (d = 6, 120 × 48)", 6), ("Live figure (d = 10, 200 × 80)", 10), ("Twice as fine (d = 20, 400 × 160)", 20)]
JS = """([d, secs]) => { const nx = 20 * d, ny = 8 * d, u = 0.1, nu = u * d / 100;
  const s = CfdLbm.create(nx, ny, { nu, u }); s.setObstacle(CfdLbm.shape(nx, ny, 'cylinder', { cx: 5 * d, cy: ny / 2 + 0.3, d })); s.reset();
  s.step(400); let n = 0; const t0 = performance.now(); while (performance.now() - t0 < secs * 1000) { s.step(20); n += 20; }
  const ms = (performance.now() - t0) / n; return { nx, ny, nodes: nx * ny, steps: n, ms_per_step: ms, mnups: nx * ny / ms / 1000,
  steps_per_frame_9ms: Math.floor(9 / ms) }; }"""

out = []
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.set_content("<html><body></body></html>")
    pg.add_script_tag(content=ENGINE.read_text())
    for name, d in GRIDS:
        r = pg.evaluate(JS, [d, 6]); r["name"] = name; r["d"] = d; out.append(r)
        print(name, f"{r['mnups']:.1f} Mnups, {r['steps_per_frame_9ms']} steps per frame")
    ua = pg.evaluate("navigator.userAgent"); b.close()
json.dump({"browser": ua, "cpu_threads": os.cpu_count(), "runs": out}, open(HERE / "out" / "browser_perf.json", "w"), indent=1)
