import asyncio,http.server,threading,functools,datetime
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8814),functools.partial(H,directory='/tmp/proto')); threading.Thread(target=srv.serve_forever,daemon=True).start()
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    c=await b.new_context(timezone_id='Europe/Paris'); pg=await c.new_page()
    await pg.clock.install(time=datetime.datetime(2026,12,13,22,0,tzinfo=datetime.timezone.utc))
    await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-nouveautes','1.17.3')")
    await pg.goto('http://127.0.0.1:8814/index.html'); await pg.wait_for_timeout(1500)
    await pg.evaluate("""()=>{state.profiles.pabc={name:'T',kind:'adult',marks:{b10:'o',b18:'b',s78:'o'},fresh:{b18:Date.now()},done:{},extra:[2],levels:{},loop:{n:3,start:'2024-01-01'}};state.order=['pabc'];pk='pabc';screen='profile';main='plan';tab='plan';selDay=todayWd();render();}""")
    get="()=>[document.querySelector('.daytitle h3').innerText,JSON.stringify(state.profiles.pabc.done),new Date().toString().slice(0,21)]"
    print('dimanche soir',await pg.evaluate(get))
    await pg.clock.set_system_time(datetime.datetime(2026,12,14,0,0,tzinfo=datetime.timezone.utc))
    dots=pg.locator('.tl-dot'); await dots.last.click(timeout=4000); await pg.wait_for_timeout(200)
    print('après minuit, un appui',await pg.evaluate(get))
    await b.close()
asyncio.run(m())
