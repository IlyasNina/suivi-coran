import sys,json,datetime; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *; from st import *
NEWS={'fr':{'t':'Quoi de neuf ?','v':'Version 1.16.18','ok':'Compris','all':'Voir toutes les nouveautés',
  'items':[('🎬','Vidéos d’aide','plus nettes, en haute qualité.'),('🎧','Écouter','choisis plusieurs sourates d’un coup.'),('📖','Al Kahf','chaque vendredi, coche ta lecture de la sourate Al Kahf.'),('🔎','Mutashabihat','surlignées directement sur les pages de ton mushaf.')],
  'h':'Nouveautés','hist':[('Décembre 2026 · 1.16.18',['Vidéos d’aide plus nettes, en haute qualité.','Test : la page du mushaf s’affiche comme dans l’onglet Coran.']),
   ('Décembre 2026 · 1.16.15 à 1.16.17',['Écouter : plusieurs sourates d’un coup.','Al Kahf à cocher chaque vendredi.','Mutashabihat surlignées sur les pages du mushaf.']),
   ('Novembre 2026',['Mode enseignant(e) : Séance, devoirs, contrôle de mouraja’a.'])]},
 'ar':{'t':'ما الجديد؟','v':'الإصدار 1.16.18','ok':'فهمت','all':'عرض كل الجديد',
  'items':[('🎬','فيديوهات المساعدة','أوضح، بجودة عالية.'),('🎧','الاستماع','اختر عدة سور دفعة واحدة.'),('📖','سورة الكهف','كل جمعة، ضع علامة على قراءتك لسورة الكهف.'),('🔎','المتشابهات','تظهر ملوّنة مباشرة في صفحات مصحفك.')],
  'h':'الجديد','hist':[('ديسمبر 2026 · 1.16.18',['فيديوهات المساعدة أوضح، بجودة عالية.','الاختبار: صفحة المصحف تظهر كما في تبويب «القرآن».']),
   ('ديسمبر 2026 · 1.16.15 إلى 1.16.17',['الاستماع: عدة سور دفعة واحدة.','سورة الكهف كل جمعة.','المتشابهات ملوّنة في صفحات المصحف.']),
   ('نوفمبر 2026',['وضع المعلّم(ة): الحصة، الواجبات، المراجعة الجماعية.'])]}}
CSS="""
.nwov{position:fixed;inset:0;background:rgba(20,30,25,.45);z-index:200;display:flex;align-items:center;justify-content:center;padding:22px}
.nwov.sheet{align-items:flex-end;padding:0}
.nwc{background:#FBF7EF;border-radius:26px;padding:22px 20px 16px;max-width:400px;width:100%;box-shadow:0 18px 50px rgba(0,0,0,.25)}
.nwov.sheet .nwc{border-radius:26px 26px 0 0;max-width:none;padding-bottom:26px}
.nwh{display:flex;align-items:center;justify-content:center;gap:10px;margin-bottom:2px}.nwh .gift{font-size:30px}
.nwh h3{margin:0;font-size:1.35rem;color:#14261E}.nwv{display:table;margin:8px auto 16px;background:#EFEAE0;color:#3A463F;font-weight:800;font-size:1rem;border-radius:999px;padding:5px 16px;letter-spacing:.2px}
.nwl{list-style:none;margin:0 0 16px;padding:0;display:flex;flex-direction:column;gap:10px}
.nwl li{display:flex;gap:12px;align-items:flex-start;background:#fff;border:1px solid #E9E2D3;border-radius:16px;padding:11px 12px;font-size:.95rem;line-height:1.35;color:#24332C}
.nwl li .e{font-size:22px;line-height:1}.nwl b{color:#0E6B5C}
.nwok{width:100%;border:0;border-radius:16px;background:#0E6B5C;color:#fff;font-weight:700;font-size:1.05rem;padding:13px;font-family:inherit}
.nwall{display:block;margin:10px auto 0;background:none;border:0;color:#7A7A70;text-decoration:underline;font-weight:600;font-family:inherit;font-size:.92rem}
.nwsec{margin:6px 16px 18px}.nwsec h3{text-align:center;margin:16px 0 10px;font-size:1.1rem}
.nwsec details{background:#fff;border:1px solid #E9E2D3;border-radius:16px;margin-bottom:8px;padding:2px 14px}
.nwsec summary{padding:11px 0;font-weight:700;color:#24332C;cursor:pointer}.nwsec ul{margin:0 0 12px;padding-inline-start:20px;color:#3a463f;line-height:1.5}
.nwnew{display:inline-block;background:#E4F1DE;color:#2F7D3A;border-radius:999px;font-size:.72rem;padding:2px 8px;margin-inline-start:8px;font-weight:700}
"""
def modal(L,sheet,icon='🆕',title=None):
    N=NEWS[L]; title=title or N['t']
    li=''.join(f"<li><span class=e>{e}</span><span><b>{a}</b> : {b}</span></li>" if L=='fr' else f"<li><span class=e>{e}</span><span><b>{a}</b>: {b}</span></li>" for e,a,b in N['items'])
    return f"<div class='nwov{' sheet' if sheet else ''}' dir='{'rtl' if L=='ar' else 'ltr'}'><div class=nwc><div class=nwh><span class=gift>{icon}</span><h3>{title}</h3></div><p class=nwv>{N['v']}</p><ul class=nwl>{li}</ul><button class=nwok>{N['ok']}</button><button class=nwall>{N['all']}</button></div></div>"
def section(L):
    N=NEWS[L]
    d=''.join(f"<details{' open' if i==0 else ''}><summary>{t}{'<span class=nwnew>'+('Nouveau' if L=='fr' else 'جديد')+'</span>' if i==0 else ''}</summary><ul>{''.join('<li>'+x+'</li>' for x in xs)}</ul></details>" for i,(t,xs) in enumerate(N['hist']))
    return f"<div class=nwsec><h3>📣 {N['h']}</h3>{d}</div>"
srv=start(port=8899)
shots=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for L in ('fr','ar'):
        ctx=b.new_context(viewport={'width':390,'height':780},device_scale_factor=2); fonts(ctx)
        ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-install-ok','1');localStorage.setItem('suivi-backup-snooze',String(Date.now()+9e9));localStorage.setItem('suivi-coran-lang','%s');localStorage.setItem('suivi-coran-v2',%s);"%(L,json.dumps(json.dumps(demo_state()))))
        pg=ctx.new_page(); pg.goto('http://localhost:8899/v2/index.html'); pg.wait_for_timeout(1200); pg.add_style_tag(content=CSS)
        T={'fr': ['Les nouveautés', 'Nouveau dans <span dir=rtl>مراجعتنا</span>', 'Ce qui a changé'], 'ar': ['الجديد', 'الجديد في مراجعتنا', 'ما الذي تغيّر']}
        for k,ti in zip(('A','B','D'),T[L]):
            pg.evaluate("(h)=>{document.querySelectorAll('.nwov').forEach(e=>e.remove()); document.body.insertAdjacentHTML('beforeend',h)}",modal(L,False,'🆕',ti)); pg.wait_for_timeout(300)
            f=f'/tmp/hdt/news/{L}_{k}.png'; pg.screenshot(path=f); shots.append(f)
        pg.evaluate("()=>document.querySelectorAll('.nwov').forEach(e=>e.remove())")
        pg.click('[data-act=help]'); pg.wait_for_timeout(600)
        pg.evaluate("(h)=>{const s=document.querySelector('.faqsep'); s.insertAdjacentHTML('beforebegin',h); const n=document.querySelector('.nwsec'); window.scrollTo(0,n.getBoundingClientRect().top+scrollY-70)}",section(L)); pg.wait_for_timeout(400)
        f=f'/tmp/hdt/news/{L}_C.png'; pg.screenshot(path=f); shots.append(f)
        ctx.close()
srv.terminate()
from PIL import Image,ImageDraw,ImageFont
W,H=780,1560; pad=40; top=110
cols=['A','B','D','C']
board=Image.new('RGB',(pad+4*(W+pad),2*(H+top)+pad),(236,232,222)); d=ImageDraw.Draw(board)
fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',44)
labels=['Icône 1 : 🆕','Icône 2 : ✨','Icône 3 : 📣','Rubrique dans l’Aide']
labels=['Titre 1','Titre 2','Titre 3','Rubrique dans l’Aide']
for r,L in enumerate(('fr','ar')):
    for c,k in enumerate(cols):
        im=Image.open(f'/tmp/hdt/news/{L}_{k}.png').convert('RGB')
        x=pad+c*(W+pad); y=r*(H+top)+top
        d.text((x,y-70),labels[c]+(' – arabe' if L=='ar' else ''),fill=(20,38,30),font=fnt)
        board.paste(im,(x,y))
board.save('/tmp/hdt/news/Maquette nouveautes v3.png'); print(board.size)
