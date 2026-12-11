import numpy as np,cv2
from PIL import Image
def inkbox(a,bg=None,d=40):
    a=a.astype(int)
    if bg is None: bg=np.median(a.reshape(-1,a.shape[-1]) if a.ndim==3 else a.reshape(-1),0)
    m=np.abs(a-bg)
    if m.ndim==3: m=m.max(-1)
    ys,xs=np.where(m>d); return xs.min(),ys.min(),xs.max()+1,ys.max()+1
def frame(t): return np.asarray(Image.open(f'/tmp/vfix/h{t}.png').convert('RGB'))
class TP:
    def __init__(s,old_img,old_box,new_png,new_css_box,scale,align,thr=0.78,pad=3):
        x0,y0,x1,y1=old_box; reg=old_img[y0:y1,x0:x1]; bx=inkbox(reg)
        s.T=cv2.cvtColor(np.ascontiguousarray(reg[bx[1]-1:bx[3]+1,bx[0]-1:bx[2]+1]),cv2.COLOR_RGB2GRAY)
        R=np.asarray(Image.open(new_png).convert('L')).astype(float); x,y,w,h=new_css_box
        c=R[int(y*4):int((y+h)*4),int(x*4):int((x+w)*4)]; b=inkbox(c); c=c[b[1]:b[3],b[0]:b[2]]
        bgv=np.median(R[int(y*4):int((y+h)*4),int(x*4):int((x+w)*4)]); ink=c.min()
        al=np.clip((bgv-c)/(bgv-ink+1e-6),0,1)
        s.A=cv2.resize(al,None,fx=scale/4,fy=scale/4,interpolation=cv2.INTER_AREA)
        s.align=align; s.thr=thr; s.pad=pad
    def __call__(s,fr,box=(45,30,495,700)):
        g=cv2.cvtColor(fr,cv2.COLOR_RGB2GRAY); X0,Y0,X1,Y1=box
        r=cv2.matchTemplate(g[Y0:Y1,X0:X1],s.T,cv2.TM_CCOEFF_NORMED); _,mv,_,ml=cv2.minMaxLoc(r)
        if mv<s.thr: return 0
        x,y=ml[0]+X0,ml[1]+Y0; h,w=s.T.shape; p=s.pad
        reg=fr[y-p:y+h+p,x-p:x+w+p].astype(int)
        ring=np.concatenate([reg[0],reg[-1],reg[:,0],reg[:,-1]]); bg=np.median(ring,0)
        d=np.abs(reg-bg).max(-1); inkc=reg[d>=np.percentile(d,97)].mean(0)
        fr[y-p:y+h+p,x-p:x+w+p]=bg.astype(np.uint8)
        ah,aw=s.A.shape; cy=y+h/2
        if s.align=='right': nx=x+w-aw
        else: nx=int(round(x+w/2-aw/2))
        ny=int(round(cy-ah/2))
        sub=fr[ny:ny+ah,nx:nx+aw].astype(float); a=s.A[...,None]
        fr[ny:ny+ah,nx:nx+aw]=np.clip(sub*(1-a)+inkc*a,0,255).astype(np.uint8)
        return 1
def build(S=1.05):
    h106=frame('106.5'); h112=frame('112')
    return [TP(h106,(140,276,386,300),'/tmp/vfix/pat_hz.png',(90,374,226,27),S,'right'),
            TP(h106,(330,303,386,322),'/tmp/vfix/pat_hz.png',(230,402,76,21),S,'right'),
            TP(h112,(150,126,205,150),'/tmp/vfix/pat_seg.png',(96.7,171.7,43.5,20),S,'center'),
            TP(h112,(330,126,400,150),'/tmp/vfix/pat_seg.png',(252.7,171.7,61.6,20),S,'center')]
