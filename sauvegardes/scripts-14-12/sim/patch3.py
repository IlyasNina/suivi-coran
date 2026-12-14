p='/tmp/proto/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("function toggleDone(sec){\n", r'''/* Appli restée ouverte : quand la date change, on repasse sur le jour d'aujourd'hui (sinon on cochait le mauvais jour). */
let dayStamp=new Date().toDateString();
function dayRoll(){
  const d=new Date().toDateString(); if(d===dayStamp) return false;
  dayStamp=d; selDay=todayWd();
  if(screen==='profile'&&(tab==='plan'||main==='plan')&&!setOpen&&!helpOpen) render();
  return true;
}
document.addEventListener('visibilitychange',()=>{ if(!document.hidden) dayRoll(); });
window.addEventListener('pageshow',dayRoll); window.addEventListener('focus',dayRoll);
setInterval(dayRoll,20000);
function toggleDone(sec){
  if(dayRoll()) return; /* premier appui après minuit : on affiche d'abord le bon jour, sans rien cocher */
''')
rep("function strikeFrag(id){\n","function strikeFrag(id){\n  if(dayRoll()) return;\n")
rep("const APP_VERSION='1.17.2';","const APP_VERSION='1.17.3';")
rep(" {v:'1.17.2',d:'12/2026',items:[", " {v:'1.17.3',d:'12/2026',items:[")
open(p,'w').write(s)
