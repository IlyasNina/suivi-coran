import math,re
src=open('/tmp/hdt/kahf3/mk.py').read()
def dots(n,r):
    els=''.join(f"<circle cx='{17+15.5*math.cos(2*math.pi*i/n-math.pi/2):.3f}' cy='{17+15.5*math.sin(2*math.pi*i/n-math.pi/2):.3f}' r='{r}' fill='%23B8860B'/>" for i in range(n))
    return "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 34 34'>"+els+"</svg>\")"
def dashes(n,frac):
    els=''
    for i in range(n):
        a0=2*math.pi*i/n-math.pi/2-math.pi/n*frac; a1=a0+2*math.pi/n*frac
        x0,y0=17+15.5*math.cos(a0),17+15.5*math.sin(a0); x1,y1=17+15.5*math.cos(a1),17+15.5*math.sin(a1)
        els+=f"<path d='M{x0:.3f} {y0:.3f} A15.5 15.5 0 0 1 {x1:.3f} {y1:.3f}' stroke='%23B8860B' stroke-width='3' stroke-linecap='round' fill='none'/>"
    return "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 34 34'>"+els+"</svg>\")"
V={'A':dots(16,1.5),'B':dots(12,1.8),'C':dashes(12,0.45),'D':dashes(8,0.5)}
names={'A':'1 · 16 petits points','B':'2 · 12 points un peu plus gros','C':'3 · 12 petits traits','D':'4 · 8 traits plus longs'}
src=src.replace("V={","V0={",1)
src=src.replace("ON=",("V={"+",".join(f"'{k}':\".tl-k .tl-dot:not(.on){{border:0!important;background:\"+{json_v!r}+\" center/34px no-repeat}}\"" for k,json_v in V.items())+"}\nON="),1)
src=re.sub(r"names=\{[^}]*\}","names="+repr(names),src)
src=src.replace("Cercle Al Kahf — 4 propositions","Cercle Al Kahf — espacement régulier").replace("/tmp/hdt/kahf3/{k}{on}.png","/tmp/hdt/kahf3/v2_{k}{on}.png").replace("Maquette cercle Al Kahf.png","Maquette cercle Al Kahf v2.png")
open('/tmp/hdt/kahf3/mk2run.py','w').write(src)
