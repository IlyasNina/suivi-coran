from playwright.sync_api import sync_playwright
import subprocess,time,json
srv=subprocess.Popen(['python3','-m','http.server','8790'],cwd='/home/claude/suivi-coran',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
out={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for lang in ['fr','ar']:
        ctx=b.new_context(viewport={'width':450,'height':690},device_scale_factor=2)
        ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','%s');Math.random=()=>0.37;"%lang)
        pg=ctx.new_page(); pg.goto('http://localhost:8790/v2/index.html'); pg.wait_for_timeout(1500)
        pg.locator('nav button').last.click(); pg.wait_for_timeout(500)
        pg.evaluate("()=>{ TS.kind='hizb'; TS.hz=1; TS.hp='h'; TS.hm='r'; render(); }"); pg.wait_for_timeout(500)
        pg.screenshot(path=f'/tmp/vv/n_setup_{lang}.png')
        out[f'setup_{lang}']=pg.evaluate("()=>{const e=[...document.querySelectorAll('button')].find(x=>/^(Juzz|جزء)$/.test(x.textContent.trim())).parentElement; const r=e.getBoundingClientRect(); return [r.x,r.y,r.width,r.height,e.className]}")
        pg.evaluate("""async()=>{ await qlLoad(); TS.kind='sur'; TS.sur=2; TS.id=110; TS.end=TS.id+3; TS.pend=TS.end; TS.words=null; const E=tExpected(); const lastv=Math.max(...E.map(e=>e.a));
          TS.words=E.map((e,i)=>({w:e.w,v:e.v,a:e.a,st:(e.a===lastv?'bad':((i>=15&&i<=18)?'unk':'ok')),h:''})); TS.heard='x'; TS.step='result'; TS.mic='idle';
          const n=8000*36, wav=new Uint8Array(44+n), dv=new DataView(wav.buffer), W=(o,t)=>{for(let i=0;i<t.length;i++)wav[o+i]=t.charCodeAt(i)}; W(0,'RIFF'); dv.setUint32(4,36+n,true); W(8,'WAVEfmt '); dv.setUint32(16,16,true); dv.setUint16(20,1,true); dv.setUint16(22,1,true); dv.setUint32(24,8000,true); dv.setUint32(28,8000,true); dv.setUint16(32,1,true); dv.setUint16(34,8,true); W(36,'data'); dv.setUint32(40,n,true); wav.fill(128,44); tRecUrl=URL.createObjectURL(new Blob([wav],{type:'audio/wav'})); render(); }""")
        pg.wait_for_timeout(2500)
        pg.evaluate("()=>{const e=document.querySelector('.tmpg'); window.scrollTo(0,e.getBoundingClientRect().top+scrollY+300)}"); pg.wait_for_timeout(500); pg.screenshot(path=f'/tmp/vv/n_res2_{lang}.png')
        print(lang,pg.evaluate("()=>[!!document.querySelector('.trep'), document.documentElement.scrollHeight]"))
        out[f'trep_{lang}']=pg.evaluate("()=>{const e=document.querySelector('.trep'); if(!e)return null; e.scrollIntoView({block:'center'}); const r=e.getBoundingClientRect(); return [r.x,r.y,r.width,r.height]}")
        pg.wait_for_timeout(1500); pg.screenshot(path=f'/tmp/vv/n_result_{lang}.png'); ctx.close()
json.dump(out,open('/tmp/vv/boxes.json','w')); print(out)
srv.terminate()
