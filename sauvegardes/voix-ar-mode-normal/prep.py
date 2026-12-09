import json,re
ch=json.load(open('/tmp/ar/chunks.json',encoding='utf8')); ch={int(k):v for k,v in ch.items()}
ch[5]=["هنا تخصص مراجعتك حقا، بحسب كمية حفظك وتفضيلاتك.","في «تعديل كل سورة على حدة»، لكل سورة سطر.","افتراضيا، ترجع السورة مرة واحدة في كل دورة.","أتريد أن تراجعها أكثر؟ اضغط على علامة الزائد.","أتريد أن تراجعها أقل لأنك تحفظها جيدا جدا؟ اضغط على علامة الناقص.","أتريد أن تستبعدها؟ اضغط على «مستبعدة».","وتستطيع أن تعيدها متى شئت."]
ch[7]=["هذه هي «مراجعتنا»: مراجعة تناسبك.","وفيها أيضا تبويبة «القرآن»، للقراءة أو المراجعة مع القارئ الذي تختاره،","و«المتشابهات»، للآيات المتشابهة،","و«الاختبار»: يعطيك التطبيق آية، وتتلو أنت ما بعدها."]
ch[2]=[ch[2][0]]+["لكل صفحة أو سورة لون. الأخضر: حفظتها جيدا."]+ch[2][2:]
json.dump({str(k):v for k,v in ch.items()},open('/tmp/ar/chunks2.json','w'),ensure_ascii=False,indent=1)
# captions render
from playwright.sync_api import sync_playwright
import os
os.makedirs('/tmp/ar/caps',exist_ok=True)
FD="/tmp/fnt/node_modules/@fontsource/scheherazade-new/files/scheherazade-new-arabic-600-normal.woff2"
html="""<style>@font-face{font-family:SN;font-weight:600;src:url(file://%s)}
body{margin:0;background:rgb(251,247,239)}
#b{width:416px;height:136px;display:flex;align-items:center;justify-content:center;text-align:center;color:rgb(20,38,30);font-family:SN,serif;line-height:1.42;direction:rtl;font-weight:600;overflow:hidden}
#t{max-width:416px}</style><div id=b><div id=t></div></div>"""%FD
G="<span style='color:#4C9A1B'>%s</span>";R="<span style='color:#C42828'>%s</span>";Y="<span style='color:#7d7d72'>%s</span>"
extra={'A':"في تبويب «اختبار»، تختار ما يختبرك فيه التطبيق: سورة أو جزءًا أو حزبًا.",
 'B':"النتيجة: "+G%"بالأخضر"+" أحسنت التلاوة، "+R%"وبالأحمر"+" أخطأت، "+Y%"وبالرمادي الداكن"+" التطبيق غير متأكد من تلاوتك.",
 'C':"وبعد التلاوة، يمكنك الاستماع إلى تسجيلك."}
items={}
for p,l in ch.items():
    for i,t in enumerate(l): items[f'p{p}_{i}']=t
for k,t in extra.items(): items['t'+k]=t
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':416,'height':136})
    open('/tmp/ar/c.html','w').write(html); pg.goto('file:///tmp/ar/c.html')
    for k,t in items.items():
        fs=pg.evaluate("""(t)=>{const e=document.getElementById('t'),b=document.getElementById('b');e.innerHTML=t;let s=31;e.style.fontSize=s+'px';while(s>20&&e.offsetHeight>130){s-=1;e.style.fontSize=s+'px'}return s}""",t)
        pg.wait_for_timeout(60); pg.screenshot(path=f'/tmp/ar/caps/{k}.png')
        if fs<27: print(k,fs,len(t.split()))
print(len(items))
