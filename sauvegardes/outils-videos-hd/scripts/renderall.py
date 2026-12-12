import sys,json; sys.path.insert(0,'/tmp/hdt')
from engine import *
s12=json.load(open('/tmp/hdt/steps12a.json')); s38=json.load(open('/tmp/hdt/steps38.json'))
steps=s12+s38
for s in steps: s['cur']=tuple(s['cur']) if s['cur'] else None
o=json.load(open('/tmp/hdt/offs.json')); G=0.15
OFF={'1':0,'2':12.85,'3':o['O3'],'4':o['O4'],'5':o['O5'],'6':o['O6'],'7':o['O7'],'8':o['O8']}
win=json.load(open('/home/claude/suivi-coran/sauvegardes/voix-ar-mode-normal/win.json'))
caps=[]
for p,O in OFF.items():
    w=win[p]; n=len(w)-1
    if p=='7': n=3
    for i in range(n):
        end=w[i+1] if i+1<len(w) else w[-1]
        if p=='7' and i==2: end=16.2+G
        caps.append((O+w[i],O+end,f'/tmp/hdt/caps/p{p}_{i}.png'))
caps.append((o['TA']+0.15,o['TA']+8.4,'/tmp/hdt/caps/tA.png'))
caps.append((o['P7B'],o['P7B']+5.5,'/tmp/hdt/caps/p7_3.png'))
caps.append((o['TB']+0.15,o['TB']+13.0,'/tmp/hdt/caps/tB.png'))
caps.append((o['TC']+0.15,o['TC']+4.5,'/tmp/hdt/caps/tC.png'))
D='/home/claude/suivi-coran/sauvegardes/voix-ar-mode-normal/'
aud=[(D+f'p{p}.ogg',OFF[p]) for p in '123456']+[('/tmp/hdt/p7a.wav',OFF['7']),('/tmp/hdt/p7b.wav',o['P7B']),(D+'p8.ogg',OFF['8']),
     ('/tmp/hdt/t1.wav',o['TA']+0.5),('/tmp/hdt/t2.wav',o['TB']+0.55),('/tmp/hdt/t3.wav',o['TC']+0.45)]
dur=OFF['8']+21.66+0.4
print('durée',dur)
render_part(steps,caps,aud,dur,sys.argv[1] if len(sys.argv)>1 else '/tmp/hdt/aide-ar-hd.mp4')
