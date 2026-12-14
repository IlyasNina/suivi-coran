import asyncio,http.server,threading,functools,json,sys,datetime
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
ROOT=sys.argv[1]; port=int(sys.argv[2])
srv=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory=ROOT)); threading.Thread(target=srv.serve_forever,daemon=True).start()
BK=json.load(open('/mnt/user-data/uploads/982dddb8-suivi-coran-2026-12-14.json'))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(); c=await b.new_context(timezone_id='Europe/Paris',viewport={'width':390,'height':844}); pg=await c.new_page()
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:200]))
    await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1')")
    await pg.goto(f'http://127.0.0.1:{port}/index.html'); await pg.wait_for_timeout(1500)
    print('fenêtre nouveautés:',await pg.evaluate("()=>{const o=document.getElementById('nwov');return o?o.innerText.slice(0,160).replace(/\\n/g,' | '):null}"))
    await pg.evaluate("()=>newsDone()")
    r=await pg.evaluate("""(bk)=>{
      const st=bk.state||bk.data||bk; const keys=Object.keys(st); if(st.profiles){ Object.assign(state,st); } else return {keys};
      const out={}; const mon=mondayOf(new Date());
      for(const id of Object.keys(state.profiles)){ const P=state.profiles[id];
        for(const t of [0,1]){ state.teacher=t; pk=id; screen='profile'; setOpen=false; helpOpen=false;
          for(const tb of ['suivi','plan','loop']){ main=tb==='plan'?'plan':'suivi'; tab=tb; for(let d=0;d<7;d++){ selDay=d; render(); if(tb!=='plan') break; } }
          if(t){ main='seance'; tab='plan'; screen='home'; render(); screen='profile'; render(); }
        }
        const w=weekPlan(id,mon); out[P.name]=w.map(d=>Math.round((d.hz&&d.hz.length?d.hz.reduce((a,z)=>a+z.w,0):d.block.reduce((a,x)=>a+itemW(x),0))*10)/10);
      }
      return out;}""",BK)
    print(json.dumps(r,ensure_ascii=False))
    # élève avec versets « en cours », pages et hizb, plusieurs répétitions
    r2=await pg.evaluate("""()=>{ const out=[]; for(const mode of ['pages','h']){ const marks={b2:'v',b3:'v',b4:'e',b5:'v'}; for(let n=78;n<=114;n++) marks['s'+n]='v';
        state.profiles={t1:{name:'E',kind:'adult',marks:marks,fresh:{},done:{},extra:[2],levels:{2:'k3'},part:{b4:3},loop:{n:7,start:wkKey(mondayOf(new Date()))}}}; if(mode==='h'){state.profiles.t1.loop.mode='h';} state.order=['t1']; pk='t1';
        for(const t of [0,1]){ state.teacher=t; screen='profile'; main='plan'; tab='plan'; for(let d=0;d<7;d++){ selDay=d; render(); } selDay=todayWd(); render(); const b=document.querySelector('[data-act="done"]'); if(b) b.click(); }
        out.push([mode,weekPlan('t1',mondayOf(new Date())).map(d=>d.block.length),JSON.stringify(state.profiles.t1.done)]); } return out; }""")
    print(r2); print('erreurs:',errs[:6]); await b.close()
asyncio.run(m())
