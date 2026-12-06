import sys, asyncio
from pathlib import Path
from playwright.async_api import async_playwright
async def main(paths):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(device_scale_factor=2)
        for f in paths:
            svg = Path(f).read_text()
            await pg.set_content(f'<html><body style="margin:0;background:#fff">{svg}</body></html>')
            el = await pg.query_selector("svg"); await el.screenshot(path=str(Path(f).with_suffix(".png")))
        await b.close()
asyncio.run(main(sys.argv[1:]))
