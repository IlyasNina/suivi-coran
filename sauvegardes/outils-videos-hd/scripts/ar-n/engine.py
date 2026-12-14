import sys,json,subprocess,math; sys.path.insert(0,'/tmp/aud')
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from setup import *
PX,PY=90,60; PW,PH=900,1380; W,H=1080,1920; FPS=30
APP='http://localhost:%d/index.html'
def demo_state(extra_marks=None):
    return {"v":2,"updatedAt":1,"createdAt":1,"backupAt":0,"settings":{"fo":2,"fb":4,"fd":7,"res":3},"order":["pamina","pilyas"],
     "profiles":{"pamina":{"name":"Amina","kind":"adult","avatar":"femme-f","extra":[2],"marks":extra_marks or {"s1":"v"}},
                 "pilyas":{"name":"Ilyas","kind":"child","avatar":"garcon-c"}},"classes":[],"groups":[]}
class Rec:
    def __init__(self,pg,out):
        self.pg=pg; self.out=out; self.steps=[]; self.i=0; self.last=None; self.k=2
    def rect(self,sel):
        try:
            bb=self.pg.locator(sel).first.bounding_box(timeout=2000)
        except Exception: return None
        return [bb['x'],bb['y'],bb['width'],bb['height']] if bb else None
    def pos(self,c):
        if c is None: return None
        if isinstance(c,(tuple,list)): return tuple(c)
        r=self.rect(c)
        if not r: raise Exception('introuvable: '+str(c))
        return (r[0]+r[2]*0.5, r[1]+r[3]*0.55)
    def map(self,t): return t
    def frame(self,t,cur=None,raw=False):
        K=self.k; self.i+=1; f=f'{self.out}/k{self.i:03d}.png'; self.pg.screenshot(path=f)
        self.steps.append(dict(t=t,png=f,hl=[],cur=(cur[0]*K/2,cur[1]*K/2) if cur else None,click=False,fade=0))
    def step(self,t,act=None,hl=(),cur=None,click=False,name=None,wait=500,hlpad=3,raw=False):
        cp=self.pos(cur)                      # position du curseur AVANT l'action
        if act: act(self.pg)
        self.pg.wait_for_timeout(wait)
        self.i+=1; f=f'{self.out}/k{self.i:03d}.png'; self.pg.screenshot(path=f)
        rects=[]
        for h in hl:
            if isinstance(h,tuple) and h and isinstance(h[0],str):
                rs=[self.rect(x) for x in h]; rs=[x for x in rs if x]
                r=[min(x[0] for x in rs),min(x[1] for x in rs),max(x[0]+x[2] for x in rs)-min(x[0] for x in rs),max(x[1]+x[3] for x in rs)-min(x[1] for x in rs)] if rs else None
            elif callable(h): r=h(self.pg)
            else: r=self.rect(h) if isinstance(h,str) else h
            if r: rects.append(tuple(r)+(hlpad,))
            else: print('  !! hl introuvable',t,h)
        K=self.k
        self.steps.append(dict(t=t,png=f,hl=[(x*K/2,y*K/2,w*K/2,h*K/2,pd*K/2) for (x,y,w,h,pd) in rects],cur=(cp[0]*K/2,cp[1]*K/2) if cp else None,click=click))

    def burst(self,t,act,dur=1.2,rate=0.6,hl=(),cur=None,click=False,maxn=70,hlpad=3,raw=False):
        """action animée filmée au ralenti : images successives sans fondu"""
        import time
        cp=self.pos(cur)
        try:
            cdp=self.pg.context.new_cdp_session(self.pg); cdp.send('Animation.enable'); cdp.send('Animation.setPlaybackRate',{'playbackRate':rate})
        except Exception as e: cdp=None; print('cdp',e)
        t0=time.time(); act(self.pg); n=0; K=self.k
        while n<maxn:
            el=(time.time()-t0)*rate
            if el>dur: break
            self.i+=1; f=f'{self.out}/k{self.i:03d}.png'; self.pg.screenshot(path=f)
            rects=[]
            if n==0:
                for h in hl:
                    r=self.rect(h) if isinstance(h,str) else h
                    if r: rects.append(tuple(r)+(hlpad,))
            self.steps.append(dict(t=t+el,png=f,hl=[(x*K/2,y*K/2,w*K/2,h*K/2,pd*K/2) for (x,y,w,h,pd) in rects],cur=(cp[0]*K/2,cp[1]*K/2) if (cp and n==0) else None,click=click and n==0,fade=0.06 if n==0 else 0,keephl=n>0))
            n+=1
        if cdp:
            try: cdp.send('Animation.setPlaybackRate',{'playbackRate':1})
            except Exception: pass
        self.pg.wait_for_timeout(300)
        return n
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def cursor_img():
    S=4; im=Image.new('RGBA',(34*S,48*S),(0,0,0,0)); d=ImageDraw.Draw(im)
    pts=[(2,2),(2,34),(10,27),(16,41),(22,38),(16,25),(27,25)]
    pts=[(x*S,y*S) for x,y in pts]
    d.polygon(pts,fill=(255,255,255,255),outline=(20,20,20,255)); d.line(pts+[pts[0]],fill=(20,20,20,255),width=int(2.2*S),joint='curve')
    return im.resize((34*2,48*2),Image.LANCZOS)
CUR=cursor_img()
def draw_overlay(img,st_prev,st,t,prevpos):
    """img: PIL RGBA phone image (900x1380) ; dessine cadre bleu + curseur + ondulation"""
    d=ImageDraw.Draw(img,'RGBA')
    ta=t-st['t']
    for (x,y,w,h,pad) in st['hl']:
        a=ease(ta/0.25)
        if a<=0: continue
        c=(63,91,208,int(255*a)); x0,y0,x1,y1=(x-pad)*2,(y-pad)*2,(x+w+pad)*2,(y+h+pad)*2
        d.rounded_rectangle([x0,y0,x1,y1],radius=28,outline=c,width=7)
def cursor_pos(steps,k,t):
    """position du curseur à l'instant t quand l'étape active est k"""
    # cherche la prochaine étape avec curseur pour animer l'approche
    cur=None
    for j in range(len(steps)):
        pass
    return None

def build_track(steps):
    """pistes du curseur : liste (t_depart, p_dep, t_arrivee, p_arr, click)"""
    tr=[]; prev=None; prevT=-9
    for s in steps:
        if s['cur'] is None: continue
        ta=s['t']-0.06; p=s['cur']
        if prev is None: tr.append((ta-0.01,p,ta,p,s['click'])); 
        else:
            td=max(prevT+0.05,ta-0.85); tr.append((td,prev,ta,p,s['click']))
        prev=p; prevT=ta
    return tr
def cursor_at(tr,t):
    if not tr: return None,None
    pos=tr[0][1]; rip=None
    for (td,p0,ta,p1,clk) in tr:
        if t>=ta:
            pos=p1
            if clk and t-ta<0.5: rip=(p1,(t-ta)/0.5)
        elif t>=td:
            k=ease((t-td)/max(0.01,ta-td)); pos=(p0[0]+(p1[0]-p0[0])*k,p0[1]+(p1[1]-p0[1])*k); break
        else: break
    if t<tr[0][2] and len(tr)>0 and tr[0][0]>t: pos=None if t<tr[0][0]-0.01 and False else pos
    return pos,rip
def make_base():
    top=np.array([187,216,202],float); mid=np.array([213,224,209],float); bot=np.array([240,230,206],float)
    y=np.linspace(0,1,H)[:,None,None]
    g=np.where(y<0.5, top+(mid-top)*(y/0.5), mid+(bot-mid)*((y-0.5)/0.5)).astype(np.uint8)
    bg=Image.fromarray(np.repeat(g,W,axis=1)).convert('RGBA')
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh); d.rounded_rectangle([PX,PY+14,PX+PW,PY+PH+14],56,fill=(40,60,50,70)); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26)))
    bx,by,bw,bh=80,1564,920,332
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh); d.rounded_rectangle([bx,by+8,bx+bw,by+bh+8],56,fill=(40,60,50,55)); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d=ImageDraw.Draw(bg); d.rounded_rectangle([bx,by,bx+bw,by+bh],56,fill=(251,247,239,255))
    d.polygon([(bx+80,by+bh-2),(bx+150,by+bh-2),(bx+112,by+bh+16)],fill=(251,247,239,255))
    return bg.convert('RGB')
def phone_mask():
    m=Image.new('L',(PW,PH),0); ImageDraw.Draw(m).rounded_rectangle([0,0,PW-1,PH-1],52,fill=255); return m
def render_part(steps,caps,audio,dur,outmp4,tag=''):
    """steps: liste d'étapes ; caps: [(t0,t1,png)] ; audio: [(fichier,debut_dans_partie)] ; dur: durée vidéo (s)"""
    base=make_base(); mask=phone_mask(); tr=build_track(steps)
    _cache={}
    def IM(i):
        if i not in _cache:
            if len(_cache)>6: _cache.pop(next(iter(_cache)))
            _cache[i]=Image.open(steps[i]['png']).convert('RGBA')
        return _cache[i]
    # cadre bleu conservé pendant les images d'une animation
    hlsrc=[]
    for i,s_ in enumerate(steps):
        hlsrc.append(hlsrc[i-1] if (s_.get('keephl') and i>0) else i)
    capi={}
    for a,b,f in caps: capi[f]=Image.open(f).convert('RGBA')
    n=int(round(dur*FPS)); FD=0.2
    cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-']
    for f,off in audio: cmd+=['-i',f]
    fc=[]; 
    for i,(f,off) in enumerate(audio): fc.append(f'[{i+1}:a]adelay={int(off*1000)}|{int(off*1000)}[a{i}]')
    if audio:
        fc.append(''.join(f'[a{i}]' for i in range(len(audio)))+f'amix=inputs={len(audio)}:normalize=0[aout]')
        cmd+=['-filter_complex',';'.join(fc),'-map','0:v','-map','[aout]','-c:a','aac','-b:a','192k']
    cmd+=['-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-t',f'{dur:.3f}','-movflags','+faststart',outmp4]
    pr=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    ts=[s['t'] for s in steps]
    for fr in range(n):
        t=fr/FPS
        k=max([i for i in range(len(steps)) if ts[i]<=t] or [0])
        im=IM(k); fd=steps[k].get('fade',FD)
        if k>0 and fd>0 and t-ts[k]<fd: im=Image.blend(IM(k-1),im,ease((t-ts[k])/fd))
        ph=im.copy()
        d=ImageDraw.Draw(ph,'RGBA')
        hk=hlsrc[k]
        for (x,y,w,h,pad) in steps[hk]['hl']:
            a=ease((t-ts[hk])/0.25)
            if a>0: d.rounded_rectangle([(x-pad)*2,(y-pad)*2,(x+w+pad)*2,(y+h+pad)*2],radius=26,outline=(63,91,208,int(255*a)),width=7)
        pos,rip=cursor_at(tr,t)
        if rip:
            (rx,ry),q=rip; r=int(10+46*ease(q)); al=int(120*(1-q)**1.3)
            lay=Image.new('RGBA',ph.size,(0,0,0,0)); ImageDraw.Draw(lay).ellipse([rx*2-r,ry*2-r,rx*2+r,ry*2+r],fill=(70,70,70,al)); ph=Image.alpha_composite(ph,lay); d=ImageDraw.Draw(ph,'RGBA')
        if pos: ph.alpha_composite(CUR,(int(pos[0]*2-4),int(pos[1]*2-4))) if (0<=pos[0]*2<PW-40 and 0<=pos[1]*2<PH-60) else None
        fm=base.copy(); fm.paste(ph.convert('RGB'),(PX,PY),mask)
        for a,b,f in caps:
            al=min(1,max(0,(t-a)/0.18))*min(1,max(0,(b+0.18-t)/0.18))
            if al>0:
                c=capi[f]; alpha=c.getchannel('A').point(lambda v:int(v*al)); fm.paste(c.convert('RGB'),(124,1564),alpha)
        pr.stdin.write(fm.tobytes())
    pr.stdin.close(); pr.wait()

FNT='/tmp/fnt/node_modules/@fontsource/'
def fonts(ctx):
    ctx.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='#nwov{display:none!important}';document.head.appendChild(s)})")
    faces=[]
    for fam,pkg,ws,subs in [('Scheherazade New','scheherazade-new',(400,700),('arabic','latin')),
                            ('Hanken Grotesk','hanken-grotesk',(400,500,600,700),('latin',)),
                            ('Bricolage Grotesque','bricolage-grotesque',(600,700),('latin',))]:
        for w in ws:
            for s in subs:
                faces.append(f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:normal;font-display:block;src:url(https://fonts.gstatic.com/local/{pkg}/{pkg}-{s}-{w}-normal.woff2) format('woff2')}}")
    css='\n'.join(faces)
    ctx.route('https://fonts.googleapis.com/**',lambda r:r.fulfill(status=200,content_type='text/css',body=css))
    def gs(r):
        u=r.request.url.split('/local/')[-1]
        try: r.fulfill(status=200,content_type='font/woff2',body=open(FNT+u.split('/')[0]+'/files/'+u.split('/')[1],'rb').read(),headers={'Access-Control-Allow-Origin':'*'})
        except Exception: r.abort()
    ctx.route('https://fonts.gstatic.com/**',gs)
