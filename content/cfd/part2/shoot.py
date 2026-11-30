"""Headless check of the Part 2 preview: console errors, each view, both widths. Screenshots to content/cfd/part2/shots/."""
import asyncio, os, subprocess, sys, time
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SH = os.path.join(HERE, "shots"); os.makedirs(SH, exist_ok=True)
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8732
async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    errs = []
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            for w, h, tag in ((1280, 900, "desk"), (390, 844, "mob")):
                pg = await b.new_page(viewport={"width": w, "height": h})
                pg.on("console", lambda m, tag=tag: errs.append(f"{tag} console {m.type}: {m.text}") if m.type in ("error", "warning") else None)
                pg.on("pageerror", lambda e, tag=tag: errs.append(f"{tag} pageerror: {e}"))
                await pg.goto(f"http://localhost:{PORT}/content/cfd/previews/part2.html", wait_until="networkidle")
                fig = pg.locator("#cfd2"); await fig.scroll_into_view_if_needed(); await pg.wait_for_timeout(1500)
                await fig.screenshot(path=f"{SH}/{tag}_tour_contour.png")
                for v in ("vector", "stream", "line", "all", "contour"):
                    await pg.click(f'#cfd2 [data-view="{v}"]'); await pg.wait_for_timeout(1200)
                    await fig.screenshot(path=f"{SH}/{tag}_{v}.png")
                # contour traps
                await pg.click('#cfd2 [data-q="u"]'); await pg.wait_for_timeout(400); await fig.screenshot(path=f"{SH}/{tag}_u_div.png")
                await pg.click('#cfd2 [data-map="rain"]'); await pg.wait_for_timeout(400); await fig.screenshot(path=f"{SH}/{tag}_u_rain.png")
                await pg.click('#cfd2 [data-q="p"]'); await pg.wait_for_timeout(400); await fig.screenshot(path=f"{SH}/{tag}_p.png")
                await pg.click('#cfd2 [data-q="speed"]'); await pg.click('#cfd2-log'); await pg.wait_for_timeout(400); await fig.screenshot(path=f"{SH}/{tag}_logspeed.png")
                await pg.click('#cfd2 [data-view="stream"]'); await pg.click('#cfd2 [data-seed="inlet"]'); await pg.wait_for_timeout(800); await fig.screenshot(path=f"{SH}/{tag}_stream_inlet.png")
                await pg.click('#cfd2 [data-st="1"]'); await pg.wait_for_timeout(500); await fig.screenshot(path=f"{SH}/{tag}_stream_true.png")
                await pg.click('#cfd2 [data-st="3"]'); await pg.click('#cfd2 [data-view="line"]'); await pg.click('#cfd2 [data-probe="h"]'); await pg.wait_for_timeout(500); await fig.screenshot(path=f"{SH}/{tag}_line_h.png")
                # drag the probe
                await pg.click('#cfd2 [data-probe="v"]'); box = await pg.locator("#cfd2-cv").bounding_box()
                await pg.mouse.move(box["x"] + box["width"] * 0.3, box["y"] + box["height"] * 0.5); await pg.mouse.down()
                await pg.mouse.move(box["x"] + box["width"] * 0.6, box["y"] + box["height"] * 0.5, steps=8); await pg.mouse.up()
                await pg.wait_for_timeout(300); await fig.screenshot(path=f"{SH}/{tag}_line_drag.png")
                print(tag, "probe", await pg.text_content("#cfd2-pos-o"), "|", await pg.text_content("#cfd2-r4"), "|", await pg.text_content("#cfd2-r4e"))
                # overflow check: anything wider than the viewport
                ow = await pg.evaluate("() => [document.documentElement.scrollWidth, window.innerWidth]")
                print(tag, "scrollWidth vs viewport", ow)
                await pg.screenshot(path=f"{SH}/{tag}_page.png", full_page=True)
                await pg.close()
            await b.close()
    finally:
        srv.terminate()
    print("ERRORS:" if errs else "no console errors", *errs, sep="\n")
asyncio.run(main())
