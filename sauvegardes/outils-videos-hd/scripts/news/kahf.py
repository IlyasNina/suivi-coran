import sys,json,datetime; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *; from st import rich_state
exec(open('/tmp/hdt/news/mock5.py').read().split("CSS=")[0].split("from engine import *; from st import *")[1])
CSS=open('/tmp/hdt/news/mock5.py').read().split('CSS="""')[1].split('"""')[0]
HIST=[('12/2026 · Version 1.16.18',True,['🎬 Vidéos d’aide : désormais en haute qualité.','🎧 Écouter : choisis maintenant plusieurs sourates d’un coup.','📖 Al Kahf : chaque vendredi, coche ta lecture de la sourate Al Kahf.','🔎 Mutashabihat : maintenant surlignées directement sur les pages de ton mushaf !','🎙️ Test : le modèle de reconnaissance vocale a été amélioré. Tu peux aussi réécouter ta récitation.','📚 Mode hizb : dans les réglages de ta Mouraja’a, révise par hizb. Tu peux désormais réviser 1 ou plusieurs hizb par jour et l’appli s’occupe du reste.']),
 ('12/2026',False,['🧑‍🏫 Mode enseignant : si tu enseignes le Quran, <span dir=rtl>مراجعتنا</span> peut t’aider à suivre tes élèves. Une vidéo explicative t’attend dans Aide.','🎙️ Test : choix par hizb, et le résultat s’affiche sur les pages du mushaf.','✏️ Pages fragiles du jour : on peut les barrer au toucher.','🎬 Vidéos : désormais en HD.']),
 ('11/2026',False,['🌍 L’appli existe en arabe.','🟢 Suivi verset par verset (vert clair « En cours »).','🎧 Onglet Écouter : choix du récitateur, répétitions, vitesse.','🔖 Marque-page dans la lecture du Coran.','🔄 Mise à jour automatique de l’appli.','🧠 Onglet Test : l’appli te donne un verset, tu récites la suite.'])]
sec="<div class=nwsec><h3>📣 Nouveautés</h3>"+''.join(f"<details{' open' if i==0 else ''}><summary>{t}{'<span class=nwnew>Nouveau</span>' if n else ''}</summary><ul>{''.join('<li>'+x+'</li>' for x in xs)}</ul></details>" for i,(t,n,xs) in enumerate(HIST))+"</div>"
KCSS=""".kpill{display:inline-block;margin-inline-start:8px;font-size:.72rem;font-weight:700;color:#6B6B60;background:#EFEAE0;border-radius:999px;padding:2px 9px;vertical-align:middle}
.tl-k.opt .tl-dot{border-style:dashed!important}
.kbonus{margin:14px 0 0;border:1.5px dashed #CFC4E3;border-radius:18px;padding:10px 12px 4px;background:#FBF9FD}
.kbonus .kbt{font-size:.78rem;font-weight:700;color:#6B4FA3;margin:0 0 4px;letter-spacing:.2px}
.ksub{display:block;font-size:.8rem;color:#7A7A70;font-weight:500;margin-top:2px}"""
FIN="<span>Mouraja’a terminée</span><span class=fck><svg width=22 height=22 viewBox='0 0 24 24' fill=none stroke=currentColor stroke-width=3 stroke-linecap=round stroke-linejoin=round><path d='M5 12.5l4.5 4.5L19 7'/></svg></span>"
srv=start(port=8901)
with sync_playwright() as p:
    b=p.chromium.launch()
    ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2); fonts(ctx)
    st=rich_state()
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-install-ok','1');localStorage.setItem('suivi-backup-snooze',String(Date.now()+9e9));localStorage.setItem('suivi-coran-lang','fr');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(st)))
    pg=ctx.new_page(); pg.clock.install(time=datetime.datetime(2026,12,11,9,0)); pg.goto('http://localhost:8901/v2/index.html'); pg.wait_for_timeout(1200)
    pg.click('text=Amina'); pg.wait_for_timeout(300); pg.click('button.tab >> nth=1'); pg.wait_for_timeout(500)
    for i in range(3):
        pg.locator('.tl-dot').nth(i).click(); pg.wait_for_timeout(300)
    pg.add_style_tag(content=CSS+KCSS)
    base=pg.evaluate("()=>document.getElementById('app').innerHTML")
    def prep(js):
        pg.evaluate("(h)=>{document.getElementById('app').innerHTML=h}",base)
        pg.evaluate("(f)=>{const fi=document.querySelector('.finish'); fi.className='finish on'; fi.innerHTML=f;}",FIN)
        pg.evaluate(js); pg.wait_for_timeout(200)
        pg.evaluate("()=>{const k=document.querySelector('.tl-k')||document.querySelector('.kbonus'); window.scrollTo(0,k.getBoundingClientRect().top+scrollY-420)}"); pg.wait_for_timeout(200)
    prep("()=>{const k=document.querySelector('.tl-k'); k.classList.add('opt'); k.querySelector('h4').insertAdjacentHTML('beforeend','<span class=kpill>Facultatif</span>')}")
    pg.screenshot(path='/tmp/hdt/news/kA.png')
    prep("()=>{const k=document.querySelector('.tl-k'); const fi=document.querySelector('.finish'); const w=document.createElement('div'); w.className='kbonus'; w.innerHTML='<p class=kbt>EN PLUS LE VENDREDI · FACULTATIF</p>'; const t=document.createElement('div'); t.className='tl'; t.appendChild(k); w.appendChild(t); fi.after(w);}")
    pg.screenshot(path='/tmp/hdt/news/kB.png')
    prep("()=>{const k=document.querySelector('.tl-k'); k.classList.add('opt'); k.querySelector('h4').insertAdjacentHTML('beforeend','<span class=ksub>Facultatif : ne compte pas pour valider ta journée.</span>')}")
    pg.screenshot(path='/tmp/hdt/news/kC.png')
    ctx2=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2); fonts(ctx2)
    ctx2.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-install-ok','1');localStorage.setItem('suivi-backup-snooze',String(Date.now()+9e9));localStorage.setItem('suivi-coran-lang','fr');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(st)))
    p2=ctx2.new_page(); p2.goto('http://localhost:8901/v2/index.html'); p2.wait_for_timeout(1000); p2.add_style_tag(content=CSS)
    p2.click('[data-act=help]'); p2.wait_for_timeout(600)
    p2.evaluate("(h)=>{const s=document.querySelector('.faqsep'); s.insertAdjacentHTML('beforebegin',h); document.querySelectorAll('.nwsec details').forEach(d=>d.open=true); const n=document.querySelector('.nwsec'); window.scrollTo(0,n.getBoundingClientRect().top+scrollY-70)}",sec)
    p2.add_style_tag(content='.nwsec ul{list-style:none;padding-inline-start:0}.nwsec li{margin:0 0 8px}')
    p2.wait_for_timeout(300); p2.screenshot(path='/tmp/hdt/news/aide1.png')
    p2.evaluate("()=>{const d=document.querySelectorAll('.nwsec details')[1]; window.scrollTo(0,d.getBoundingClientRect().top+scrollY-80)}"); p2.wait_for_timeout(300); p2.screenshot(path='/tmp/hdt/news/aide2.png')
srv.terminate()
from PIL import Image,ImageDraw,ImageFont
fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40)
ims=[Image.open(f'/tmp/hdt/news/k{k}.png') for k in 'ABC']; W,H=ims[0].size
c=Image.new('RGB',(3*W+160,H+100),(236,232,222)); d=ImageDraw.Draw(c)
for i,(im,l) in enumerate(zip(ims,['A · Pastille « Facultatif »','B · À part, sous la validation','C · Phrase d’explication'])):
    c.paste(im,(40+i*(W+40),90)); d.text((40+i*(W+40),25),l,fill=(20,38,30),font=fnt)
c.save('/tmp/hdt/news/Maquette Al Kahf facultatif.png')
a=Image.open('/tmp/hdt/news/aide1.png'); b2=Image.open('/tmp/hdt/news/aide2.png')
c=Image.new('RGB',(a.width*2+40,a.height),(236,232,222)); c.paste(a,(0,0)); c.paste(b2,(a.width+40,0)); c.save('/tmp/hdt/news/Aide nouveautes.png')
