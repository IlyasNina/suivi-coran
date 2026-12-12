import sys,json; sys.path.insert(0,'/tmp/hdt')
from engine import *
steps=json.load(open('/tmp/hdt/steps12a.json'))
for s in steps: s['cur']=tuple(s['cur']) if s['cur'] else None
O=12.85
win=json.load(open('/home/claude/suivi-coran/sauvegardes/voix-ar-mode-normal/win.json'))
caps=[]
w1=win['1']; 
for i in range(len(w1)-1): caps.append((w1[i],w1[i+1],f'/tmp/hdt/caps/p1_{i}.png'))
w2=win['2']
for i in range(len(w2)-1): caps.append((O+w2[i],O+w2[i+1],f'/tmp/hdt/caps/p2_{i}.png'))
import glob; print(glob.glob('/home/claude/suivi-coran/sauvegardes/voix-ar-mode-normal/p[12].*'))
D='/home/claude/suivi-coran/sauvegardes/voix-ar-mode-normal/'
import sys
if len(sys.argv)>1: render_part(steps,caps,[(D+'p2.ogg',O)],O+10,'/tmp/hdt/essai_clic.mp4')
else: render_part(steps,caps,[(D+'p1.ogg',0),(D+'p2.ogg',O)],O+47.25,'/tmp/hdt/ar_p12.mp4')
