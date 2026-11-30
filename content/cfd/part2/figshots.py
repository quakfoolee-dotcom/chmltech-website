import asyncio, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT="/home/claude/chmltech-website"; SH=ROOT+"/content/cfd/part2/shots"
async def main():
    srv=subprocess.Popen([sys.executable,"-m","http.server","8734"],cwd=ROOT,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":1280,"height":900})
            await pg.goto("http://localhost:8734/content/cfd/previews/part2.html",wait_until="networkidle"); await pg.wait_for_timeout(1500)
            figs=pg.locator("article figure")
            n=await figs.count(); print("figures",n)
            for i in range(n):
                await figs.nth(i).screenshot(path=f"{SH}/fig_{i+1}.png")
            await pg.locator("article").screenshot(path=f"{SH}/article_desk.png")
            # katex rendered?
            print("katex", await pg.locator(".katex").count(), "tables", await pg.locator("article table").count())
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
