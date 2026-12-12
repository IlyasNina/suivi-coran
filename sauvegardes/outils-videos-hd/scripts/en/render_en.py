import sys,json; sys.path.insert(0,'/tmp/hdt')
from engine import *
steps=json.load(open('/tmp/hdt/en/steps_part.json'))
for s in steps: s['cur']=tuple(s['cur']) if s['cur'] else None
OFF=json.load(open('/tmp/hdt/en/offs.json')); G=0.15
D='/home/claude/suivi-coran/sauvegardes/voix-ar-mode-enseignant/'
win=json.load(open(D+'win.json')); ch=json.load(open(D+'chunks.json',encoding='utf8'))
DUR=[21.3465,19.1665,24.2265,33.1065,44.8065,29.4265,27.9265,17.0665,20.0865,22.8865,25.7665]
caps=[]
for p in range(1,12):
    w=win[str(p)]; n=len(ch[str(p)]); O=OFF[p-1]
    for i in range(n):
        end=w[i+1] if i+1<len(w) else DUR[p-1]
        if i==n-1: end=DUR[p-1]+G-0.05
        caps.append((O+w[i],O+end,f'/tmp/hdt/caps_en/p{p}_{i}.png'))
aud=[(D+f'p{p}.ogg',OFF[p-1]) for p in range(1,12)]
dur=OFF[11]+0.3
print('durée',dur)
render_part(steps,caps,aud,dur,sys.argv[1] if len(sys.argv)>1 else '/tmp/hdt/en/aide-enseignant-ar-hd.mp4')
