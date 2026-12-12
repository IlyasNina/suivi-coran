import re
DAY={'ثلاثاء':1,'أربعاء':2,'اثنين':0}
def conv_main(src,outp,kfmap):
    s=open(src).read()
    s=s.replace("from engine import *","from engine import *\nsys.path.insert(0,'/tmp/hdt/fr'); from remap import M\n_st=Rec.step\ndef _step(self,t,*a,raw=False,**k): return _st(self,t if raw else M(t),*a,**k)\nRec.step=_step\n_bu=Rec.burst\ndef _burst(self,t,*a,raw=False,**k): return _bu(self,t if raw else M(t),*a,**k)\nRec.burst=_burst\n_fr=Rec.frame\ndef _frame(self,t,*a,raw=False,**k): return _fr(self,t if raw else M(t),*a,**k)\nRec.frame=_frame\nRec.map=lambda self,t:M(t)",1)
    s=s.replace("localStorage.setItem('suivi-coran-lang','ar')","localStorage.setItem('suivi-coran-lang','fr')")
    s=s.replace("""TAB=lambda n:'button.tab:has-text("%s")'%n""","""TAB=lambda n:'button.tab >> nth=%d'%{'المتابعة':0,'المراجعة':1,'القرآن':2,'اختبار':3}[n]""")
    s=s.replace('جزء عمّ','Juzz Amma')
    for k,v in DAY.items(): s=s.replace(f'[data-act=day]:has-text("{k}")',f'[data-act=day] >> nth={v}')
    s=s.replace('[data-act=hzmode]:has-text("الحزب")','[data-act=hzmode] >> nth=1').replace('[data-act=hzmode]:has-text("الصفحات")','[data-act=hzmode] >> nth=0')
    s=s.replace("""ROW=lambda n:'div.lvrow:has(span:text-is("%s"))'%n""","""ARN={'الفاتحة':1,'البقرة':2,'الإخلاص':112,'الفلق':113,'الناس':114,'التكاثر':102,'العصر':103,'المطففين':83}\nFRN={}\nROW=lambda n:'div.lvrow:has(span:text-is("%s"))'%FRN[ARN[n]]""")
    s=s.replace("    R=Rec(pg,","    [FRN.__setitem__(v,pg.evaluate(f'SUR[{v-1}].fr')) for v in ARN.values()] if 'ARN' in globals() else None\n    R=Rec(pg,",1)
    s=s.replace('h3:has-text("أسئلة شائعة"), h2:has-text("أسئلة شائعة"), :text-is("أسئلة شائعة")',':text-is("Questions fréquentes")')
    s=s.replace('الإبلاغ عن خطأ','Signaler une erreur')
    for a,b in kfmap: s=s.replace(a,b)
    open(outp,'w').write(s)
def conv_en(src,outp):
    s=open(src).read()
    s=s.replace("from engine import *; from st_en import *","from engine import *; from st_en import *\nsys.path.insert(0,'/tmp/hdt/fr'); from remap_en import M\n_st=Rec.step\ndef _step(self,t,*a,raw=False,**k): return _st(self,t if raw else M(t),*a,**k)\nRec.step=_step\n_bu=Rec.burst\ndef _burst(self,t,*a,raw=False,**k): return _bu(self,t if raw else M(t),*a,**k)\nRec.burst=_burst\n_fr=Rec.frame\ndef _frame(self,t,*a,raw=False,**k): return _fr(self,t if raw else M(t),*a,**k)\nRec.frame=_frame\nRec.map=lambda self,t:M(t)")
    s=s.replace("localStorage.setItem('suivi-coran-lang','ar')","localStorage.setItem('suivi-coran-lang','fr')")
    s=s.replace("""TAB=lambda n:'button.tab:has-text("%s")'%n""","""TAB=lambda n:'button.tab >> nth=%d'%{'المتابعة':0,'الحصة':1,'القرآن':2,'اختبار':3}[n]""")
    for a,b in [('أمينة','Amina'),('صوفيا','Sofia'),('فاطمة','Fatimatou'),('ياسمين','Yasmine'),('خديجة','Khadija'),('مريم','Maryam'),('هاجر','Hajar'),('نور','Nour'),
            ('الأحد ٩ صباحا','Dimanche 9h'),('المتقدمات','Sœurs avancées'),('clsfilter]:has-text("الأحد")','clsfilter]:has-text("Dimanche")'),
            ("'input[placeholder=\"الاسم\"]'","'#creator input.field >> nth=0'"),('[data-act=zonej]:has-text("عم")','[data-act=zonej] >> nth=0'),
            ('[data-act=zonesur]:has-text("آل عمران")','[data-act=zonesur] >> nth=1'),('[data-act=zoneh]:has-text("الحزب 8")','[data-act=zoneh] >> nth=3'),
            ('الإبلاغ عن خطأ','Signaler une erreur'),('text=للتسميع','text=À réciter'),("'/tmp/hdt/kfen'","'/tmp/hdt/fr/kfen'"),("'/tmp/hdt/en/steps_part.json'","'/tmp/hdt/fr/steps_en.json'"),
            ("port=8895","port=8898"),("localhost:8895","localhost:8898"),("open('/tmp/hdt/en/offs.json','w')","open('/tmp/hdt/fr/offs_en_ar.json','w')")]:
        s=s.replace(a,b)
    open(outp,'w').write(s)
    left=[w for w in re.findall(r'[؀-ۿ]+',s) if w not in ('المتابعة','الحصة','القرآن','اختبار')]
    if left: print('reste arabe',left[:10])
def all_fr():
    conv_main('/tmp/hdt/part12.py','/tmp/hdt/fr/p12.py',[("'/tmp/hdt/kf12'","'/tmp/hdt/fr/kf12'"),("'/tmp/hdt/steps12a.json'","'/tmp/hdt/fr/steps12.json'"),("port=8878","port=8896"),("localhost:8878","localhost:8896")])
    conv_main('/tmp/hdt/part38.py','/tmp/hdt/fr/p38.py',[("'/tmp/hdt/kf38'","'/tmp/hdt/fr/kf38'"),("'/tmp/hdt/kf38t'","'/tmp/hdt/fr/kf38t'"),("'/tmp/hdt/steps38.json'","'/tmp/hdt/fr/steps38.json'"),("port=8890","port=8897"),("localhost:8890","localhost:8897"),("open('/tmp/hdt/offs.json','w')","open('/tmp/hdt/fr/offs_ar.json','w')")])
    conv_en('/tmp/hdt/en/rec_en.py','/tmp/hdt/fr/rec_en_fr.py')
