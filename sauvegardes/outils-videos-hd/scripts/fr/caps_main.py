import sys,json; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from setup import *
FN='/tmp/fnt/node_modules/@fontsource/'
HTML="""<style>@font-face{font-family:HG;font-weight:600;src:url(file://%shanken-grotesk/files/hanken-grotesk-latin-600-normal.woff2)}
@font-face{font-family:TJ;font-weight:500;src:url(file://%stajawal/files/tajawal-arabic-500-normal.woff2)}
body{margin:0;background:transparent}#b{width:832px;height:332px;display:flex;align-items:center;justify-content:center;text-align:center;color:rgb(20,38,30);font-family:HG,TJ,sans-serif;font-weight:600;line-height:1.32;overflow:hidden}#t{max-width:832px}</style><div id=b><div id=t></div></div>"""%(FN,FN)
G="<span style='color:#4C9A1B'>%s</span>";R="<span style='color:#C42828'>%s</span>";Y="<span style='color:#7d7d72'>%s</span>"
M='<span dir=rtl style="font-family:TJ">مراجعتنا</span>'
CAPS=[(0.0,3.8,'<span dir=rtl style="font-family:TJ;font-size:1.15em">السلام عليكم ورحمة الله وبركاته.</span>'),
(4.0,8.3,f"Voici {M} : ton appli pour suivre ta mémorisation, organiser ta révision et celle de tes enfants."),
(8.5,11.6,"Tout part du Suivi."),(11.8,16.1,"Chaque page ou sourate a une couleur."),(16.2,18.9,"Le vert : acquis, tu la connais bien."),
(19.1,21.6,"L’orange avec une croix : fragile, tu te trompes encore."),(21.8,24.9,"Le bleu : nouveau, tu viens de l’apprendre."),
(25.0,27.6,"Choisis une couleur, puis touche la page."),(27.6,31.7,"Ces couleurs vont commander toute ta révision."),
(31.7,41.6,"Une autre couleur peut être débloquée : le vert clair, pour suivre ta mémorisation verset par verset, de façon plus précise."),
(41.8,45.2,"Pour l’activer, touche le bouton Réglages, puis « Suivi par verset »."),(45.2,49.1,"Tu choisis où tu en es dans la sourate,"),
(49.1,51.3,"et les versets déjà appris entrent dans ta révision jadida."),(51.3,54.3,"Voyons ce que ça change dans la Mouraja’a."),
(54.5,56.8,"Chaque jour, tu as trois parties."),(57.0,60.4,"La révision qadima : tes pages vertes, dans l’ordre."),
(60.6,65.7,"Les pages fragiles, en orange : elles reviennent plus souvent, pour les consolider."),
(65.9,69.2,"Et la révision jadida : tes pages bleues, chaque jour, jusqu’à ce qu’elles passent au vert toutes seules."),
(69.2,74.3,"Chaque jour reprend là où la veille s’est arrêtée."),(74.3,79.0,"Quand tu as fini une partie, touche son rond."),
(79.0,81.0,"Quand tout est coché, ta mouraja’a du jour est terminée."),(81.0,84.3,"Passons aux réglages pour personnaliser ta mouraja’a."),
(84.5,89.3,"Tu choisis comment réviser : par pages, ou par hizb si tu es plus avancé(e)."),
(89.5,94.7,"La durée de la boucle : c’est le délai pour réviser tout ce que tu as appris."),
(94.9,101.3,"Si tu révises par hizb, tu peux également choisir ta quantité par jour : l’appli calcule alors la durée de ta boucle automatiquement."),
(101.5,103.8,"Combien de temps une page jadida reste bleue."),
(104.0,107.5,"Et combien de fois reviennent tes pages fragiles. C’est le réglage par défaut, pour tout ton hifdh."),
(107.7,117.8,"C’est ici que tu personnalises vraiment ta révision, selon ta quantité de hifdh et tes préférences."),
(118.0,120.5,"Dans « Affiner sourate par sourate », chaque sourate a sa ligne."),(120.7,122.3,"Par défaut, elle revient une fois par boucle."),
(122.3,123.7,"Tu veux plus souvent ? Touche le plus."),(123.7,127.1,"Tu veux l’espacer parce que tu la connais très bien ? Touche le moins."),
(127.1,133.5,"Tu veux la retirer ? Touche « Retirer » : tu pourras la remettre quand tu veux."),
(133.7,138.7,"Maintenant, les pages fragiles. Le réglage de base s’applique à toutes tes sourates."),
(138.7,148.2,"Mais certaines parties de ton hifdh doivent être revues plus souvent, n’est-ce pas ? Imaginons une sœur qui a mémorisé Juzz Amma et la moitié de la sourate Al Baqara."),
(148.2,158.0,"Elle veut réviser en priorité la sourate Al Baqara. Sur la première ligne, elle touche le plus : ses pages vertes reviendront quatre fois par boucle, au lieu d’une."),
(158.0,167.1,"Juste en dessous, sur la ligne « Pages fragiles », elle touche le plus : ses pages orange reviendront cinq fois par boucle, au lieu de trois."),
(167.1,171.9,"Pour Juzz Amma : elle décide d’exclure des sourates qu’elle connaît depuis des années,"),
(172.0,174.7,"d’espacer la révision de certaines sourates acquises,"),(174.7,178.2,"et de revoir ses pages fragiles trois fois par boucle."),
(178.2,180.6,f"C’est ça, {M} : une révision qui s’adapte à toi."),
(180.8,189.1,"Il y a aussi l’onglet Coran, pour lire ou réviser avec le récitateur de ton choix,"),
(189.3,191.7,"les mutashabihat pour les versets qui se ressemblent,"),
(192.0,199.2,"Dans l’onglet Test, tu choisis sur quoi l’appli t’interroge : une sourate, un juzz ou un hizb."),
(199.5,203.2,"et le Test : l’application te donne un verset, tu récites la suite."),
(203.6,216.3,"Résultat : "+G%"en vert"+", tu as bien récité ; "+R%"en rouge"+", tu t’es trompé(e) ; "+Y%"en gris foncé"+", l’appli n’est pas sûre de ta récitation."),
(216.6,220.8,"Après ta récitation, tu peux réécouter ton enregistrement."),
(221.1,225.0,f"Un problème ? Une question sur le fonctionnement de {M} ?"),(225.2,228.8,"Il y a l’onglet « Aide » avec une FAQ."),
(229.0,231.8,"Sinon, tu peux aussi nous contacter dans « Signaler une erreur »."),(232.1,234.8,"Qu’Allah vous préserve et fasse de vous des gens du Quran.")]
out=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_context(viewport={'width':832,'height':332}).new_page(); open('/tmp/hdt/cap_fr.html','w').write(HTML); pg.goto('file:///tmp/hdt/cap_fr.html'); pg.wait_for_timeout(600); 
    for i,(a,z,t) in enumerate(CAPS):
        pg.evaluate("""(t)=>{const e=document.getElementById('t'); e.innerHTML=t; let fs=54; e.style.fontSize=fs+'px'; while(e.scrollHeight>318&&fs>30){fs-=2; e.style.fontSize=fs+'px';} }""",t)
        pg.wait_for_timeout(50); f=f'/tmp/hdt/caps_fr/m{i}.png'; pg.screenshot(path=f,omit_background=True); out.append((a,z,f))
    print(pg.evaluate('[...document.fonts].map(f=>f.family+f.status).join()'))
json.dump(out,open('/tmp/hdt/fr/caps_main.json','w')); print(len(out))
