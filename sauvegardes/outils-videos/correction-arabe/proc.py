import json,numpy as np,cv2,sys
sys.path.insert(0,'/tmp/vfix')
from tpl import *
G=json.load(open('/tmp/vfix/geo.json'))
O=G['old']['rows']; V2=G['v2']['rows']
REF_S=O['الفجر']; REF_E=O['الفجر|e']; NEW_S=V2['الفجر']; NEW_E=V2['الفجر|e']
ROWN=[k for k in O if not k.endswith('|e')]
LVN=list(G['old']['lv'])
def rel(r):  # offsets relative to b textbox top-left (old) and sw
    b=r['b']; R=r['row']
    return dict(rowy=R[1]-b[1],rowh=R[3],swx=r['sw'][0]-b[0],swy=r['sw'][1]-b[1])
def ringbg(img,x0,y0,x1,y1,r=2):
    H,W=img.shape[:2]; X0,Y0,X1,Y1=max(0,x0-r),max(0,y0-r),min(W,x1+r),min(H,y1+r)
    reg=img[Y0:Y1,X0:X1].astype(int)
    ring=np.concatenate([reg[:r].reshape(-1,3),reg[-r:].reshape(-1,3),reg[:,:r].reshape(-1,3),reg[:,-r:].reshape(-1,3)])
    return np.median(ring,0)
class Proc:
    def __init__(s,scale,box=(45,30,495,700),thr=0.8,lvthr=0.85,do_rows=True,do_lv=False,lscale=1.04):
        s.s=scale; s.ls=lscale; s.subthr=0.3; s.box=box; s.thr=thr; s.lvthr=lvthr; s.do_rows=do_rows; s.do_lv=do_lv
        s.T={n:btpl(n,'row',scale) for n in ROWN}
        s.L={n:btpl(n,'lv',lscale) for n in LVN}
    def detect(s,g,T,thr):
        x0,y0,x1,y1=s.box; sub=g[y0:y1,x0:x1]; dets=[]
        for n,t in T.items():
            r=cv2.matchTemplate(sub,t,cv2.TM_CCOEFF_NORMED)
            ys,xs=np.where(r>thr)
            for y,x in zip(ys,xs): dets.append((r[y,x],n,x+x0+2*s.s,y+y0+2*s.s,t.shape))
        dets.sort(key=lambda d:-d[0]); keep=[]
        for d in dets:
            if all(abs(d[3]-k[3])>12*s.s or abs(d[2]-k[2])>40*s.s for k in keep): keep.append(d)
        return keep
    def row(s,fr,orig,name,bx,by):
        S=s.s; o=O[name]; bw=o['b'][2]*S; bh=o['b'][3]*S
        H,W=orig.shape[:2]
        def ink(x0,y0,x1,y1,bg,d=40):
            x0,y0,x1,y1=[int(round(v)) for v in (x0,y0,x1,y1)]
            x0=max(0,x0);y0=max(0,y0);x1=min(W,x1);y1=min(H,y1)
            if x1<=x0 or y1<=y0: return None
            m=np.abs(orig[y0:y1,x0:x1].astype(int)-bg).max(-1)>d; ys,xs=np.where(m)
            if len(xs)==0: return None
            return [x0+xs.min(),y0+ys.min(),x0+xs.max()+1,y0+ys.max()+1]
        def dark(x0,y0,x1,y1):
            x0,y0,x1,y1=[int(round(v)) for v in (x0,y0,x1,y1)]; x0=max(0,x0);y0=max(0,y0);x1=min(W,x1);y1=min(H,y1)
            if x1<=x0 or y1<=y0: return None
            a=orig[y0:y1,x0:x1].astype(int); m=(a.max(-1)<150)&((a.max(-1)-a.min(-1))<50); ys,xs=np.where(m)
            if len(xs)<5: return None
            return [x0+xs.min(),y0+ys.min(),x0+xs.max()+1,y0+ys.max()+1]
        cands=[]; s.why=[]
        # vérification forte : la ligne « سورة N · صفحة P » de CETTE sourate est juste sous le nom
        st=crop2(OLD_E if False else OLD_S,o['sub'])
        st=cv2.resize(st,(max(4,int(round(st.shape[1]/2*S))),max(4,int(round(st.shape[0]/2*S)))),interpolation=cv2.INTER_AREA)
        gx0,gy0=int(bx-12*S),int(by+bh-2*S); win=cv2.cvtColor(np.ascontiguousarray(orig[gy0:gy0+int(40*S),gx0:gx0+st.shape[1]+int(24*S)]),cv2.COLOR_RGB2GRAY)
        if win.shape[0]<st.shape[0] or win.shape[1]<st.shape[1]: s.why.append('subwin'); return False
        sv=cv2.minMaxLoc(cv2.matchTemplate(win,st,cv2.TM_CCOEFF_NORMED))[1]; s.subscore=sv
        if sv<s.subthr: s.why.append(('sub',round(sv,2))); return False
        # hauteur réelle de la carte : bord du bas sous le nom
        rt0=by-(REF_S['b'][1]-REF_S['row'][1])*S; cx=int(bx-5*S)
        bgp0=orig[int(by):int(by+bh), cx:cx+3].reshape(-1,3).astype(int); bg0=np.median(bgp0,0)
        Hm=None
        for yy_ in range(int(by+bh+4*S), min(H-1,int(rt0+115*S))):
            seg=np.abs(orig[yy_,cx:int(cx+40*S)].astype(int)-bg0).max(-1)>10
            if seg.mean()>0.9: Hm=yy_-rt0; break
        if Hm is None: s.why.append('noH'); return False
        Elist=[Hm>82*S]
        for E in Elist:
            R=REF_E if E else REF_S; NR=NEW_E if E else NEW_S
            oy=lambda key: (R[key][1]-R['row'][1])*S
            rt=by-(R['b'][1]-R['row'][1])*S; rh=R['row'][3]*S
            if rt<0 or rt+rh>H: continue
            bgp=orig[int(rt+3*S):int(rt+rh-3*S), int(bx):int(bx+bw+60*S)].reshape(-1,3).astype(int)
            if len(bgp)==0: continue
            bg=np.median(bgp,0)
            # bouton : à droite
            sw_top=rt+oy('sw'); yy=int(round(sw_top+(3 if E else 6)*S))
            start=int(bx+bw+4*S)
            dl=np.abs(orig[yy,start:min(W,start+int(320*S))].astype(int)-bg).max(-1)
            if len(dl)==0 or dl.max()<8: s.why.append('noswl'); continue
            th=max(8,0.5*np.percentile(dl,90)); idx=np.where(dl>th)[0]
            # premier bloc continu (trous <=3) d'au moins 30 px
            swl=None; i0=idx[0]; prev=idx[0]
            for kk in list(idx[1:])+[10**9]:
                if kk-prev>4:
                    if prev-i0>=30*S: swl=start+i0; runend=start+prev+1; break
                    i0=kk
                prev=kk
            if swl is None: s.why.append('noswl'); continue
            bw_=runend-swl
            if not (28*S<=bw_<=58*S): s.why.append(('bw',bw_)); continue
            colx=int(swl+6*S); col=np.abs(orig[int(sw_top+4*S):int(sw_top+40*S),colx].astype(int)-bg).max(-1)>8
            if col.mean()<0.85: s.why.append(('col',col.mean())); continue
            sub_box=ink(bx-2,rt+oy('sub')-1,swl-8*S,rt+oy('sub')+o['sub'][3]*S+1,bg)
            ar_r=bx-12*S; ar_l=ar_r-o['ar'][2]*S
            arb=dark(ar_l+2*S,rt+4*S,ar_r+2*S,rt+rh-4*S)
            if arb is None or (arb[2]-arb[0])<8*S: s.why.append('noar'); continue
            barok=True; bary=None
            if E:
                fr_=[]
                for yv in range(int(rt+40*S),int(rt+rh-8*S)):
                    seg=np.abs(orig[yv,int(bx+2):int(swl-16*S)].astype(int)-bg).max(-1)>10
                    fr_.append((yv,seg.mean() if seg.size else 0))
                ys_=[yv for yv,f in fr_ if f>0.8]
                if ys_:
                    y0_=ys_[0]; y1_=y0_
                    while y1_+1 in ys_: y1_+=1
                    if 3<=y1_-y0_+1<=14*S: bary=(y0_,y1_+1)
                barok=bary is not None
            if not barok: s.why.append('bar'); continue
            cands.append((E,R,NR,rt,rh,bg,swl,arb,sub_box,oy,ar_l,bary))
        if not cands: return False
        E,R,NR,rt,rh,bg,swl,arb,sub_box,oy,ar_l,bary=cands[-1]
        p=int(round(2*S))
        if E and bary and sub_box: sub_box[3]=min(sub_box[3],bary[0]-1)
        pieces=[('ar',arb)]
        if sub_box: pieces.append(('sub',sub_box))
        if E:
            pieces.append(('bar',[int(bx),bary[0],int(round(swl-12*S)),bary[1]]))
            lb=ink(bx-2,bary[1]+2,swl-10*S,bary[1]+24*S,bg)
            if lb: pieces.append(('leg',lb))
        bold=ink(bx-2,by-2,bx+bw+3,by+bh+2,bg)
        cr={}
        for k,b in pieces: cr[k]=orig[b[1]-p:b[3]+p,b[0]-p:b[2]+p].copy()
        for k,b in pieces+([('b',bold)] if bold else []):
            fr[b[1]-p:b[3]+p,b[0]-p:b[2]+p]=ringbg(orig,b[0]-p,b[1]-p,b[2]+p,b[3]+p)
        def nb(key): v=NR[key]; return [swl+(v[0]-NR['sw'][0])*S, rt+(v[1]-NR['row'][1])*S, v[2]*S, v[3]*S]
        # décalage vertical : position du texte dans sa boîte (police identique)
        for k,b in pieces:
            img=cr[k]; hh,ww=img.shape[:2]
            if k=='bar':
                n=nb('bar'); x0=int(round(ar_l)); x1=int(round(swl-12*S)); img=cv2.resize(img,(x1-x0+2*p,hh),interpolation=cv2.INTER_CUBIC); X0=x0-p; Y0=int(round(n[1]))-p
            else:
                key={'ar':'ar','sub':'sub','leg':'leg'}[k]
                ob_top=rt+oy(key); dy=b[1]-ob_top   # décalage de l'encre dans la boîte
                n=nb(key); X1=int(round(swl-12*S))+p+ (0 if k!='ar' else 0); X0=X1-ww; Y0=int(round(n[1]+dy))-p
            hh,ww=img.shape[:2]
            if Y0<0 or X0<0 or Y0+hh>H or X0+ww>W: continue
            reg=fr[Y0:Y0+hh,X0:X0+ww]; m=(np.abs(img.astype(int)-bg).max(-1)>6); reg[m]=img[m]
        return True
    def lv(s,fr,orig,name,bx,by):
        S=s.ls; b=G['old']['lv'][name]['b']; bw,bh=b[2]*S,b[3]*S; H,W=orig.shape[:2]
        y0,y1=int(by-4*S),int(by+bh+4*S); x0,x1=int(max(0,bx-340*S)),int(bx-6*S)
        if y0<0 or y1>H: return False
        bgp=orig[y0:y1,int(bx-60*S):int(bx-8*S)].reshape(-1,3).astype(int); bg=np.median(bgp,0)
        d=np.abs(orig[y0:y1,x0:x1].astype(int)-bg).max(-1); m=d>45
        cols=np.where(m.any(0))[0]
        if len(cols)==0: return False
        # bloc d'encre le plus à droite (le nom gris), groupes séparés par >25 px vides
        grp=[[cols[0],cols[0]]]
        for c in cols[1:]:
            if c-grp[-1][1]>10*S: grp.append([c,c])
            else: grp[-1][1]=c
        grp=[g for g in grp if m[:,g[0]:g[1]+1].mean()<0.6 and g[1]-g[0]>3]
        if not grp: return False
        cnt=[m[:,a:b+1].sum() for a,b in grp]; g0,g1=grp[int(np.argmax(cnt))]
        rows=np.where(m[:,g0:g1+1].any(1))[0]
        cb=[x0+g0,y0+rows.min(),x0+g1+1,y0+rows.max()+1]
        bi=np.where((np.abs(orig[int(by-2):int(by+bh+2),int(bx-2):int(bx+bw+3)].astype(int)-bg).max(-1)>35))
        if len(bi[0])==0: return False
        bb=[int(bx-2)+bi[1].min(),int(by-2)+bi[0].min(),int(bx-2)+bi[1].max()+1,int(by-2)+bi[0].max()+1]
        if (cb[2]-cb[0])<10*S or (cb[2]-cb[0])>130*S: return False
        p=int(round(2*S)); img=orig[cb[1]-p:cb[3]+p,cb[0]-p:cb[2]+p].copy()
        bgc=ringbg(orig,cb[0]-p,cb[1]-p,cb[2]+p,cb[3]+p); bgb=ringbg(orig,bb[0]-p,bb[1]-p,bb[2]+p,bb[3]+p)
        fr[cb[1]-p:cb[3]+p,cb[0]-p:cb[2]+p]=bgc; fr[bb[1]-p:bb[3]+p,bb[0]-p:bb[2]+p]=bgb
        X1=bb[2]+p; X0=X1-img.shape[1]; Y0=cb[1]-p
        reg=fr[Y0:Y0+img.shape[0],X0:X1]; a=np.clip((np.abs(img.astype(float)-bgc).max(-1)-4)/30,0,1)[...,None]
        tgt=reg.astype(float); reg[:]=np.clip(tgt*(1-a)+(img.astype(float)-bgc+tgt)*a,0,255).astype(np.uint8)
        return True
    def __call__(s,fr):
        g=cv2.cvtColor(fr,cv2.COLOR_RGB2GRAY); orig=fr.copy(); n=0
        if s.do_rows:
            base=s.s
            for sc,name,x,y,_ in s.detect(g,s.T,0.62):
                best=(0,base,x,y)
                for ss in np.arange(base-0.08,base+0.081,0.02):
                    t=btpl(name,'row',ss); X0=int(max(0,x-2*ss-8)); Y0=int(max(0,y-2*ss-8))
                    win=g[Y0:Y0+t.shape[0]+16,X0:X0+t.shape[1]+16]
                    if win.shape[0]<t.shape[0] or win.shape[1]<t.shape[1]: continue
                    r=cv2.matchTemplate(win,t,cv2.TM_CCOEFF_NORMED); _,mv,_,ml=cv2.minMaxLoc(r)
                    if mv>best[0]: best=(mv,ss,X0+ml[0]+2*ss,Y0+ml[1]+2*ss)
                if best[0]<s.thr: continue
                s.s=best[1]; n+=s.row(fr,orig,name,best[2],best[3]); s.s=base
        if s.do_lv:
            for sc,name,x,y,_ in s.detect(g,s.L,s.lvthr): n+=s.lv(fr,orig,name,x,y)
        return n
