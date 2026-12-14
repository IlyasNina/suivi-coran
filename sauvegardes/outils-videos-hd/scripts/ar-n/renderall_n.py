import sys,json,subprocess; sys.path.insert(0,'/tmp/hdt')
from engine import *
from timeline_ar import O3n,O4n,O5n,O7n,TBn,TCn,O8n,END
import capgen
s12=json.load(open('/tmp/hdt/steps12n.json')); s38=json.load(open('/tmp/hdt/steps38n.json'))
steps=s12+s38
for s in steps: s['cur']=tuple(s['cur']) if s['cur'] else None
steps.sort(key=lambda s:s['t'])
D='/home/claude/suivi-coran/sauvegardes/voix-ar-mode-normal/'; V='/home/claude/var/'
win=json.load(open(D+'win.json')); ch=json.load(open('/tmp/ar/chunks2.json')); R=json.load(open(V+'sent.json'))
caps=[]; items={}
def old(p,O,idx,shift=0):
    w=win[p]
    for i in idx:
        caps.append((O+w[i]+shift,O+w[i+1]+shift,f'/tmp/hdt/caps/p{p}_{i}.png'))
def new(key,O,starts,end):
    for i,t in enumerate(R[key]['s']):
        k=f'n_{key}_{i}'; items[k]=t
        a=O+starts[i]; b=O+(starts[i+1]-0.15 if i+1<len(starts) else end)
        caps.append((a+0.05,b,f'/tmp/hdt/caps_n/{k}.png'))
old('1',0,range(len(win['1'])-1)); old('2',12.85,range(len(win['2'])-1))
w3=win['3']; caps.append((O3n+w3[0],O3n+w3[1],'/tmp/hdt/caps/p3_0.png')); caps.append((O3n+w3[1],O3n+6.3,'/tmp/hdt/caps/p3_1.png'))
new('a1',O3n+6.38,R['a1']['t'],14.6)
for i in (5,6,7): caps.append((O3n+21.14+w3[i]-24.7,O3n+21.14+w3[i+1]-24.7,f'/tmp/hdt/caps/p3_{i}.png'))
a2=[t+2.5 if t>3.13 else t for t in R['a2']['t']]; new('a2',O4n,a2,38.4)
new('a3',O5n,R['a3']['t'],87.1); new('a4',O7n,R['a4']['t'],24.3)
caps.append((TBn+0.15,TBn+13.0,'/tmp/hdt/caps/tB.png')); caps.append((TCn+0.15,TCn+4.5,'/tmp/hdt/caps/tC.png'))
old('8',O8n,range(len(win['8'])-1))
caps.sort()
for x,y in zip(caps,caps[1:]): assert x[1]<=y[0]+0.02,(x,y)
import os
_g=capgen.gen
def gen2(items):
    import shutil
    _g(items)
    for k in items: shutil.move(f'/tmp/hdt/caps/{k}.png',f'/tmp/hdt/caps_n/{k}.png')
gen2(items)
def cut(src,a,b,out):
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-ss',str(a)]+(['-to',str(b)] if b else [])+['-ac','1','-ar','48000',out],check=True); return out
aud=[(D+'p1.ogg',0),(D+'p2.ogg',12.85),
     (cut(D+'p3.ogg',0,6.38,V+'p3a.wav'),O3n),(V+'a1.mp3',O3n+6.38),(cut(D+'p3.ogg',24.7,None,V+'p3b.wav'),O3n+21.14),
     (cut(V+'a2.mp3',0,3.13,V+'a2a.wav'),O4n),(cut(V+'a2.mp3',3.13,None,V+'a2b.wav'),O4n+5.63),
     (V+'a3.mp3',O5n),(V+'a4.mp3',O7n),('/tmp/hdt/t2.wav',TBn+0.55),('/tmp/hdt/t3.wav',TCn+0.45),(D+'p8.ogg',O8n)]
json.dump(dict(caps=caps,aud=aud),open(V+'plan.json','w'),ensure_ascii=False)
print('durée',END,len(caps))
render_part(steps,caps,aud,END,sys.argv[1])
