import sys,json; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from setup import *
exec(open('/tmp/hdt/fr/caps_main.py').read().split('G="')[0].split('from setup import *')[1])
H=lambda w:f"<span style='background:#E4E0D4;border-radius:8px;padding:0 6px'>{w}</span>"
S=H('Suivi'); SE=H('Séance')
M='<span dir=rtl style="font-family:TJ">مراجعتنا</span>'
CAPS=[(0.0,4.4,f"Tu enseignes le Quran ? {M} peut t’aider à faire le suivi de tes élèves."),
(4.4,7.6,"Sur l’écran d’accueil, active le « Mode enseignant(e) »."),
(7.6,14.4,"Ton suivi personnel n’est pas supprimé : quand tu désactives le mode, tu retrouves tes profils perso."),
(14.4,22.6,"Commence par créer une classe : touche le plus et donne-lui un nom, par exemple « Dimanche 9h »."),
(22.7,31.8,"Touche ensuite « Ajouter un profil » : écris le prénom de ton élève, choisis la classe. Chaque élève appartient à une classe."),
(31.8,35.4,"Clique sur un élève."),
(35.4,40.8,f"Le {S} dans le Mode Enseignant(e) fonctionne avec 3 couleurs : acquis, en cours, et pas appris."),
(40.8,48.4,"Ton élève est en train d’apprendre Al Fajr : choisis « en cours », touche la sourate et règle jusqu’où elle a déjà appris."),
(48.4,52.5,"Ton élève connaît déjà 10 versets et tu les as déjà validés."),
(52.5,56.8,f"L’onglet {SE} est ton écran de cours. Choisis ta classe."),
(56.8,62.2,"Le bouton « Live » ouvre le lien Zoom ou Telegram de ta classe, pour démarrer ton cours."),
(62.2,74.0,"Chaque élève a une carte. Elle te montre si l’élève est présent ou absent, ce qu’il doit réciter aujourd’hui, et une case « A récité » pour savoir qui est déjà passé si jamais tu as beaucoup d’élèves."),
(74.0,77.3,"Touche sa carte pour l’ouvrir et voir le détail."),
(77.5,81.3,f"Ce que tu as noté dans le {S} impacte la {SE} du jour."),
(81.3,89.5,f"Voici ce que Sofia devra réciter : Al Fajr à partir du verset 11, puisque les 10 premiers versets sont validés dans le {S}."),
(89.5,93.7,"C’est toi qui règles jusqu’où elle récite, avec le plus et le moins."),
(93.7,99.0,"Quand elle a fini de réciter, touche « Validé » ou « À revoir »."),
(99.0,104.6,f"Si tu touches « Validé », le {S} se met automatiquement à jour : tu n’as rien à faire."),
(104.6,109.5,f"Dans le {S}, la sourate affiche maintenant 15 versets acquis sur 30."),
(109.5,113.6,"À la prochaine séance, elle devra réciter à partir du verset 16."),
(113.6,120.5,f"Si tu touches « À revoir », son {S} ne change pas : la sourate passe dans « Pour la prochaine séance »."),
(120.5,128.3,"Et si elle récite toute la sourate ? Règle la limite jusqu’au verset 30 et touche « Validé »."),
(128.3,133.9,"La sourate suivante, Al Ghashiyah, est proposée automatiquement pour la prochaine séance."),
(133.9,138.5,f"Et dans le {S}, Al Fajr passe en acquis."),
(138.5,143.4,"En dessous, « Pour la prochaine séance » : l’appli propose la suite."),
(143.4,148.2,"Pour la changer, utilise le moins et le plus et règle jusqu’où l’élève doit apprendre."),
(148.2,154.8,"Tu peux aussi ajouter la sourate ou la page suivante, ou demander à l’élève de réviser un hizb."),
(154.8,158.3,"Pour retirer une ligne, swipe vers la gauche."),
(158.3,170.2,f"Quand la séance est finie, touche « Devoirs » : un message récapitulant les devoirs est prêt à être envoyé à tes élèves. Tu gagnes du temps : il est écrit automatiquement, d’après le {S} et la {SE}."),
(170.2,176.3,f"En bas de la {SE}, « Contrôle mouraja’a » interroge toute la classe sur ce qu’elle a déjà appris."),
(176.3,182.0,f"Choisis un juzz ou un hizb : l’appli donne à chaque élève une partie qu’il connaît, d’après son {S}."),
(182.0,184.8,"Tu peux changer l’ordre avec la poignée."),
(184.8,198.9,"Voici une autre classe, plus avancée. Tu interroges sur la fin de la sourate Al Imran."),
(198.9,208.1,f"L’appli tient compte de l’avancement de chaque élève dans le {S}. Ici, 2 sœurs seulement ont mémorisé ce hizb. Il n’y a qu’elles qui seront interrogées."),
(208.1,211.9,"Les deux autres n’y sont pas encore : elles apparaissent en bas."),
(211.9,216.9,"Pour sauvegarder, touche l’icône de réglages, puis « Sauvegarder »."),
(216.9,223.8,"Quand tu as fini, désactive le « Mode enseignant(e) » sur l’accueil : tes élèves disparaissent et ton suivi personnel revient."),
(223.8,225.0,"Rien n’est perdu."),
(225.0,231.8,"Une question, un problème ? Dans les réglages, touche « Signaler une erreur » : tu peux nous écrire.")]
out=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_context(viewport={'width':832,'height':332}).new_page(); open('/tmp/hdt/cap_fr.html','w').write(HTML); pg.goto('file:///tmp/hdt/cap_fr.html'); pg.wait_for_timeout(500)
    for i,(a,z,t) in enumerate(CAPS):
        pg.evaluate("""(t)=>{const e=document.getElementById('t'); e.innerHTML=t; let fs=54; e.style.fontSize=fs+'px'; while(e.scrollHeight>318&&fs>30){fs-=2; e.style.fontSize=fs+'px';} }""",t)
        pg.wait_for_timeout(50); f=f'/tmp/hdt/caps_fr/e{i}.png'; pg.screenshot(path=f,omit_background=True); out.append((a,z,f))
    print(pg.evaluate('[...document.fonts].map(f=>f.family+f.status).join()'))
json.dump(out,open('/tmp/hdt/fr/caps_en.json','w')); print(len(out))
