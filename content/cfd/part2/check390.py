"""Red-team M3/m4/m8/m9 checks at 390 and 1280 px: plot type size, static figure widths, along-channel readout, inlet-only tracers."""
import asyncio, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT = "/home/claude/chmltech-website"; SH = ROOT + "/content/cfd/part2/shots"
JS_FS = """sel => { const t=[...document.querySelectorAll(sel+' text')]; if(!t.length) return null;
  const s=t.map(e=>parseFloat(getComputedStyle(e).fontSize)*e.ownerSVGElement.getBoundingClientRect().width/e.ownerSVGElement.viewBox.baseVal.width);
  return [Math.min(...s).toFixed(1), Math.max(...s).toFixed(1)]; }"""
async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", "8737"], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            for w in (390, 1280):
                pg = await b.new_page(viewport={"width": w, "height": 900}); errs = []
                pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto("http://localhost:8737/content/cfd/previews/part2.html", wait_until="networkidle"); await pg.wait_for_timeout(1200)
                await pg.click('#cfd2 [data-view="line"]'); await pg.wait_for_timeout(500)
                print(w, "line-plot type px (min,max):", await pg.evaluate(JS_FS, "#cfd2-psvg"))
                await pg.locator("#cfd2").screenshot(path=f"{SH}/w{w}_line.png")
                await pg.click('#cfd2 [data-probe="h"]'); await pg.wait_for_timeout(200)
                await pg.eval_on_selector("#cfd2-pos", "e => { e.value = 31; e.dispatchEvent(new Event('input')); }")   # y = -0.46
                await pg.wait_for_timeout(300)
                print(w, "along y=-0.46:", await pg.text_content("#cfd2-pos-o"), "|", await pg.text_content("#cfd2-r4"), "|", await pg.text_content("#cfd2-r4e"))
                await pg.click('#cfd2 [data-view="all"]'); await pg.wait_for_timeout(800)
                print(w, "compare-all plot type px:", await pg.evaluate(JS_FS, ".cfd2-cell"))
                await pg.locator("#cfd2").screenshot(path=f"{SH}/w{w}_all.png")
                await pg.click('#cfd2 [data-view="stream"]'); await pg.click('#cfd2 [data-seed="inlet"]'); await pg.wait_for_timeout(2500)
                await pg.locator("#cfd2-cv").screenshot(path=f"{SH}/w{w}_inlet_tracers.png")
                for i, f in enumerate(["figure:nth-of-type(1)", "figure:nth-of-type(3)"]):
                    r = await pg.evaluate("""sel => { const fs=[...document.querySelectorAll('article figure')].filter(f=>!f.id);
                        return fs.map(f => { const v=[...f.querySelectorAll('svg')].find(s=>s.getBoundingClientRect().width>0);
                          const ts=[...v.querySelectorAll('text')].map(e=>parseFloat(getComputedStyle(e).fontSize)*v.getBoundingClientRect().width/v.viewBox.baseVal.width);
                          return {svgW: Math.round(v.getBoundingClientRect().width), figW: Math.round(f.getBoundingClientRect().width), minType: Math.min(...ts).toFixed(1)}; }); }""", f)
                    if i == 0: print(w, "static figures:", r)
                for k, el in enumerate(await pg.locator("article figure:not(#cfd2)").all()):
                    await el.screenshot(path=f"{SH}/w{w}_fig{2 * k + 1}.png")
                print(w, "page errors:", errs or "none")
                await pg.close()
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
