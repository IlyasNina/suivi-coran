import subprocess,numpy as np,sys,json,time
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
SRC,REF,LANG,OUT=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4]
NAME={'ar':'أمينة','fr':'Amina'}[LANG]
FPS=30; X0,Y0,WW,HH,R=45,30,450,690,30; S=4
# ---- 1. écran neuf + position du bouton
srv=subprocess.Popen(['python3','-m','http.server','8791'],cwd='/home/claude/suivi-coran',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690},device_scale_factor=2)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','%s');Math.random=()=>0.37;"%LANG)
    pg=ctx.new_page(); pg.goto('http://localhost:8791/v2/index.html'); pg.wait_for_timeout(1200)
    pg.click('[data-act=newadult]'); pg.wait_for_timeout(400)
    pg.locator('input').first.fill(NAME); pg.locator('[data-act=avpick]').first.click(); pg.click('[data-act=create]'); pg.wait_for_timeout(900)
    pg.locator('[data-act=tab]').first.click(); pg.wait_for_timeout(900)
    pg.evaluate("()=>{const e=document.querySelector('[data-act=shareapp]'); const r=e.getBoundingClientRect(); window.scrollTo(0,scrollY+r.top-190)}"); pg.wait_for_timeout(600)
    pg.screenshot(path='/tmp/ui/new_%s.png'%LANG)
    box=pg.evaluate("()=>{const bs=[...document.querySelectorAll('button,a')];const sh=document.querySelector('[data-act=shareapp]');const nx=sh.parentElement.querySelectorAll('button,a');const e=[...nx].find(x=>x!==sh&&x.getBoundingClientRect().top>sh.getBoundingClientRect().top); const r=e.getBoundingClientRect(); return [r.x,r.y,r.width,r.height]}")
    ctx.close(); b.close()
srv.terminate(); print('bouton',box)
im=Image.open('/tmp/ui/new_%s.png'%LANG).convert('RGB').resize((WW*S,HH*S),Image.LANCZOS); d=ImageDraw.Draw(im); x,y,w,h=box; pad=4
d.rounded_rectangle([(x-pad)*S,(y-pad)*S,(x+w+pad)*S,(y+h+pad)*S],radius=14*S,outline=(45,91,191),width=3*S)
NEW=im.resize((WW,HH),Image.LANCZOS)
m=Image.new('L',(WW*S,HH*S),0); ImageDraw.Draw(m).rounded_rectangle([0,0,WW*S-1,HH*S-1],radius=R*S,fill=255); MASK=m.resize((WW,HH),Image.LANCZOS)
# curseur
def cursor_img():
    c=Image.new('RGBA',(40*4,56*4),(0,0,0,0)); dd=ImageDraw.Draw(c)
    pts=[(2,2),(2,40),(11,32),(18,48),(25,45),(18,30),(31,30)]
    pts=[(a*4,b_*4) for a,b_ in pts]; dd.polygon(pts,fill=(255,255,255,255)); 
    inner=[(4*4+0,6*4),(4*4,34*4),(11*4,28*4),(19*4,44*4),(22*4,43*4),(15*4,27*4),(26*4,27*4)]
    dd.polygon(inner,fill=(20,20,20,255)); return c.resize((40,56),Image.LANCZOS)
CUR=cursor_img()
# ---- 2. trouver la fenêtre (images ressemblant à la scène de référence)
raw=subprocess.run(['ffmpeg','-v','error','-i',SRC,'-vf',f'crop={WW}:{HH}:{X0}:{Y0},scale=90:138,format=gray','-f','rawvideo','-'],capture_output=True).stdout
A=np.frombuffer(raw,np.uint8).reshape(-1,138,90).astype(float); N=len(A)
r=int(REF*FPS); dif=np.abs(A-A[r]).mean((1,2))
a=r
while a>0 and dif[a-1]<7: a-=1
bnd=r
while bnd<N-1 and dif[bnd+1]<7: bnd+=1
print('fenêtre',a/FPS,bnd/FPS,'sur',N/FPS)
L=12
END=bnd>=N-3
tg=b'' if END else subprocess.run(['ffmpeg','-v','error','-ss',str((bnd+L+1)/FPS),'-i',SRC,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
TPH=None if END else Image.frombuffer('RGB',(540,960),tg,'raw','RGB',0,1).copy().crop((X0,Y0,X0+WW,Y0+HH))
pr=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,a-L-1)/FPS),'-i',SRC,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
PRE=Image.frombuffer('RGB',(540,960),pr,'raw','RGB',0,1).copy().crop((X0,Y0,X0+WW,Y0+HH))
# ---- 3. réécriture
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=10**8)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-r','30','-i','-','-i',SRC,'-map','0:v','-map','1:a','-c:v','libx264','-preset','slow','-crf','22','-pix_fmt','yuv420p','-r','30','-movflags','+faststart','-c:a','copy','-shortest',OUT],stdin=subprocess.PIPE)
FS=540*960*3; F=7
bx,by=x+w*0.55,y+h*0.62   # pointe du curseur sur le bouton
sx,sy=bx+40,by-150
for i in range(N):
    buf=dec.stdout.read(FS)
    if len(buf)<FS: break
    if a-L<=i<a:
        fr=Image.frombuffer('RGB',(540,960),buf,'raw','RGB',0,1).copy()
        base=NEW.copy().convert('RGBA'); base.alpha_composite(CUR,(int(sx-2),int(sy-2))); base=base.convert('RGB')
        beta=(i-(a-L)+1)/(L+1); ph=Image.blend(PRE,base,beta)
        fr.paste(ph,(X0,Y0),MASK); buf=fr.tobytes()
    if (not END) and bnd<i<=bnd+L:
        fr=Image.frombuffer('RGB',(540,960),buf,'raw','RGB',0,1).copy()
        base=NEW.copy(); k=bnd-a; t=k/FPS; e=min(1,t/1.0); e=e*e*(3-2*e); cx=sx+(bx-sx)*e; cy=sy+(by-sy)*e
        base=base.convert('RGBA'); base.alpha_composite(CUR,(int(cx-2),int(cy-2))); base=base.convert('RGB')
        beta=(i-bnd)/(L+1); ph=Image.blend(base,TPH,beta)
        fr.paste(ph,(X0,Y0),MASK); buf=fr.tobytes()
    if a<=i<=bnd:
        fr=Image.frombuffer('RGB',(540,960),buf,'raw','RGB',0,1).copy()
        new=fr.copy(); new.paste(NEW,(X0,Y0),MASK)
        k=i-a; t=k/FPS
        e=min(1,t/1.0); e=e*e*(3-2*e); cx=sx+(bx-sx)*e; cy=sy+(by-sy)*e
        new.paste(CUR,(int(X0+cx-2),int(Y0+cy-2)),CUR)
        al=1
        fr=Image.blend(fr,new,al) if al<1 else new
        buf=fr.tobytes()
    enc.stdin.write(buf)
enc.stdin.close(); enc.wait(); dec.wait(); print('ok',OUT)
