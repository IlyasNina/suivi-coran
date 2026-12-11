import json,numpy as np,cv2
from PIL import Image
G=json.load(open('/tmp/vfix/geo.json'))
def load(nm,which):
    im=Image.open(f'/tmp/vfix/{nm}_{which}.png').convert('L'); return np.asarray(im)
OLD_S=load('old','suivi_full'); OLD_E=load('old','suivi_e'); OLD_L=load('old','loop_full')
def crop2(img,box,pad=2):
    x,y,w,h=box; x0,y0=int((x-pad)*2),int((y-pad)*2); x1,y1=int(np.ceil((x+w+pad)*2)),int(np.ceil((y+h+pad)*2))
    return img[y0:y1,x0:x1]
def btpl(name,kind='row',s=1.0):
    if kind=='row': r=G['old']['rows'][name]; img=OLD_E if name.endswith('|e') else OLD_S; box=r['b']
    else: r=G['old']['lv'][name]; img=OLD_L; box=r['b']
    c=crop2(img,box); w,h=c.shape[1],c.shape[0]
    return cv2.resize(c,(max(4,int(round(w/2*s))),max(4,int(round(h/2*s)))),interpolation=cv2.INTER_AREA)
