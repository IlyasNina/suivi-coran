import asyncio,http.server,threading,functools
from playwright.async_api import async_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/suivi-coran')
H.log_message=lambda *a:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8765),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','fr');localStorage.setItem('suivi-coran-nouveautes','1.17.1')")
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://127.0.0.1:8765/v2/index.html'); await pg.wait_for_timeout(1500)
    await pg.click('.nav >> text=Coran'); await pg.wait_for_timeout(500)
    await pg.click('[data-act=qmuta]'); await pg.wait_for_timeout(1000)
    await pg.screenshot(path='/tmp/a.png')
    print(await pg.evaluate("document.body.innerText.slice(0,500)"),errs)
    await b.close()
asyncio.run(m())
