"""Headless check of the preview: console errors, figure live, controls, screenshots at 1280 and 390 px."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = "http://localhost:8764/content/cfd/previews/part4.html"
OUT = "/home/claude/chmltech-website/content/cfd/part4/shots/"

async def run():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for w, h in ((1280, 900), (390, 844)):
            pg = await b.new_page(viewport={"width": w, "height": h})
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type in ("error", "warning") else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto(URL); await pg.wait_for_timeout(1500)
            fig = pg.locator("#cfd4"); await fig.scroll_into_view_if_needed(); await pg.wait_for_timeout(2500)
            live = await pg.locator("#cfd4-live").is_visible()
            print(w, "live", live, "say:", (await pg.locator("#cfd4-say").inner_text())[:80])
            await fig.screenshot(path=f"{OUT}fig_{w}_tour.png")
            await pg.locator("[data-m='0']").click(); await pg.wait_for_timeout(1200)
            print(w, "after k-e click xr:", await pg.locator("#cfd4-xr").inner_text(), await pg.locator("[data-m='0']").get_attribute("aria-pressed"))
            await fig.screenshot(path=f"{OUT}fig_{w}_ke.png")
            await pg.locator("[data-view='nut']").click(); await pg.wait_for_timeout(800)
            await fig.screenshot(path=f"{OUT}fig_{w}_ke_nut.png")
            await pg.locator("#cfd4-all").click(); await pg.wait_for_timeout(1500)
            await fig.screenshot(path=f"{OUT}fig_{w}_all.png")
            await pg.locator("[data-view='speed']").click()
            # page overflow check
            ov = await pg.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1")
            print(w, "horizontal overflow:", ov)
            await pg.screenshot(path=f"{OUT}page_{w}.png", full_page=True)
            print(w, "console:", errs)
            await pg.close()
        await b.close()
asyncio.run(run())
