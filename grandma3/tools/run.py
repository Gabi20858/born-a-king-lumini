import asyncio, subprocess, time, json
from playwright.async_api import async_playwright
async def main():
    srv=subprocess.Popen(['python3','-m','http.server','8790'],cwd='/tmp/t3d',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        pg=await b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:8790/exp.html'); await pg.wait_for_function('window.__ready===true',timeout=90000)
        r=await pg.evaluate("window.__exp()"); json.dump(r,open('/tmp/ma/cues.json','w'),ensure_ascii=False,indent=0)
        print(len(r),'cues; erori',errs); await b.close()
    srv.kill()
asyncio.run(main())
