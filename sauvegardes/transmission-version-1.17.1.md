# Transmission — version 1.17.1 (déployée le 14/12/2026 vers 01h40, sur son « déploie »)

Règles toujours valables : `claude/transmission-version-1.16.13.md` §0 et règle SHARE_MSG / NEWS de `claude/transmission-version-1.16.18.md`. En bref :
- Rien n'est déployé sans son mot exact « déploie ». « Validé » ou « c'est bon » ne suffisent pas.
- Maquette d'abord pour tout changement visible, puis lien test, puis « déploie ».
- Ne rien générer ni changer sans son accord ; ne changer que ce qu'elle demande.
- Répondre en français, court, lisible sur téléphone.
- Après chaque mise à jour de v2 : renvoyer https://ilyasnina.github.io/suivi-coran/v2/ avec l'étiquette « test HHhMM ».
- À chaque changement de numéro : NEWS + SHARE_MSG (FR + AR, « vous »). Si deux versions se suivent de près, la nouvelle reprend les nouveautés de la précédente.
- **Ne jamais dégrader la qualité HD des vidéos** : refaire le rendu avec les mêmes outils et réglages (libx264 crf 15, 1080×1920, 30 i/s), jamais réencoder une vidéo existante.
- Ne jamais dire qu'on a testé sur iPhone : les tests sont faits avec Playwright sur ordinateur.

## 1. Ce que contient la 1.17.1 (racine = v2, identiques)
- FAQ en 6 rubriques (FR + AR) ; questions « boucle » et « x fois par boucle » avant « verset par verset » ; nouvelles questions « Est-ce que l'appli recueille mes données ? » (Non…) et « Puis-je personnaliser mon avatar ? ».
- Les sourates entières notées fragiles comptent dans le qadim.
- Réglages : « Une page fragile revient (en plus du qadim) : », « Réglage par défaut pour tout le juzz : » (cadre doré), « Règle la fréquence de chaque sourate si besoin. », « Aujourd'hui, c'est le jour X de ta boucle. » + lien « Changer » à la suite. Phrase « Enregistre ici la durée… » supprimée.
- Boutons : − / + ronds en relief (34 px, écart 4 px) ; « ✕ Retirer » / « ↺ Remettre » petits, croix rouge léger, sourate retirée avec contour gris clair (#cfcfcc) ; « Modifier » en relief.
- Vidéos d'aide mode normal FR (`aide.mp4?v=38`, 3 min 54) et AR (`aide-ar.mp4?v=19`, 4 min 48) refaites. Vidéos enseignant inchangées (`?v=27` FR, `?v=10` AR).
- NEWS[0] = 1.17.1 : « 🛠️ Correctifs : amélioration de l'interface. » puis les 5 lignes de la 1.16.21 (avatars, Écouter, Mutashabihat, Test, Mode hizb). AR : « 🛠️ إصلاحات: تحسين الواجهة. ». SHARE_MSG FR et AR : même ligne ajoutée en tête des nouveautés.
- version.json et v2/version.json = {"v":"1.17.1"}. Sauvegarde de la 1.16.21 : `sauvegardes/1.16.21/index.html`.
- Vérifié sur la version locale de la racine (ordinateur) : « Version 1.17.1 », fenêtre « Les nouveautés » FR et AR, bonnes vidéos appelées.

## 2. Les voix des vidéos (ElevenLabs)
- Habiba a un compte ElevenLabs. Voix clonée de son mari, nommée « mohamed » (clone instantané fait à partir d'un extrait de 1 min 50 de l'ancienne vidéo FR : `sauvegardes/voix-fr-elevenlabs/voix-mari-echantillon.mp3`).
- Méthode qui marche : **Text to Speech**, voix « mohamed », modèle **Eleven v4**. Langue « Auto » pour le français, « Arabe » pour l'arabe. Le Voice Changer ne marchait pas (accent français sur les mots arabes).
- Dans le texte français, écrire les mots arabes en lettres arabes. Écritures validées à l'écoute : قَدِيمَة, جَدِيدَة, حِفْظ, البَقَرَة, مُرَاجَعَتُنَا, القُرْآن, المُتَشَابِهَات, حِزْب, et **جُوزْ عَمَّا** / **جُوزْ** pour « Juzz Amma » / « juzz » (sinon il dit « jouzz amm » ou « djaz »).
- Audios gardés : `sauvegardes/voix-fr-elevenlabs/a1..a4.mp3` et `sauvegardes/voix-ar-elevenlabs/a1..a4.mp3` (+ `sent.json` = début de chaque phrase, calculé d'après les pauses). Piste son FR complète : `piste-son-complete-fr.wav`.
- Le reste des vidéos garde l'ancienne voix enregistrée par son mari (parties 1, 2, fin de la partie 3, conclusion ; en FR aussi le début de la partie 4 et le résultat du Test).

## 3. Textes français finaux (voix ElevenLabs)
Audio 1 (remplace 3 lignes de la Mouraja'a) :
La révision قَدِيمَة : ce que tu as mémorisé.
Les pages fragiles, en orange : elles s'ajoutent en plus de ta révision قَدِيمَة, pour les consolider.
Et la révision جَدِيدَة : tes pages bleues, à réviser chaque jour.

Audio 2 (4 phrases insérées dans les réglages principaux) :
Passons maintenant aux réglages principaux.
Combien de temps une page جَدِيدَة reste bleue, avant de passer en révision قَدِيمَة.
Et combien de fois tu révises tes pages fragiles.
Dans les réglages principaux, tu définis les réglages pour tout ton حِفْظ.

Audio 3 (Affiner sourate par sourate, en entier) :
Dans « Affiner sourate par sourate », c'est ici que tu personnalises vraiment ta révision. Chaque sourate ou جُوزْ a sa ligne. Par défaut, tout revient 1 fois par boucle.
Tu veux la réviser plus souvent ? Touche le plus.
Tu veux la réviser moins souvent ? Touche le moins.
Tu veux l'exclure de ta révision ? Touche « Retirer ».
Tu peux aussi modifier sourate par sourate la révision de tes pages fragiles.
Rappelle-toi : dans les réglages principaux, tu as enregistré combien de fois tu révises tes pages fragiles, pour tout ton حِفْظ.
Ici, tu peux personnaliser sourate par sourate, car il y a des parties plus fragiles que d'autres.
Prenons l'exemple d'une sœur qui a mémorisé جُوزْ عَمَّا et la moitié de la sourate البَقَرَة. Elle veut réviser en priorité البَقَرَة : elle touche le plus. Elle révisera la sourate 4 fois par boucle.
Juste en dessous, dans « Pages fragiles », elle touche le plus : ses pages fragiles reviendront 4 fois par boucle, au lieu de 2.
Pour جُوزْ عَمَّا, elle révise le جُوزْ 1 fois par boucle, mais elle choisit de revoir ses sourates fragiles 3 fois par boucle.
Elle exclut certaines sourates qu'elle connaît depuis des années. Elle espace la révision de sourates fluides.
C'est ça, مُرَاجَعَتُنَا : une révision qui s'adapte à toi.

Audio 4 (onglets) :
Il y a aussi l'onglet القُرْآن, pour lire ou réviser avec le récitateur de ton choix, l'onglet المُتَشَابِهَات pour retrouver les versets qui se ressemblent en feuilletant le القُرْآن.
Enfin, il y a l'onglet Test : tu choisis sur quoi l'appli t'interroge : une sourate, un جُوزْ ou un حِزْب.
L'application te donne un verset, tu récites la suite.

(Sous-titres : mêmes phrases en lettres latines — qadima, jadida, hifdh, Juzz Amma, Al Baqara, Coran/Quran, « Mutashabihat » avec majuscule.)

## 4. Textes arabes finaux (voix ElevenLabs, langue Arabe)
Audio 1 :
المُرَاجَعَةُ القَدِيمَةُ: مَا حَفِظْتَهُ.
الصَّفَحَاتُ الضَّعِيفَةُ، البُرْتُقَالِيَّةُ: تُضَافُ إِلَى مُرَاجَعَتِكَ القَدِيمَةِ لِتَقْوِيَتِهَا.
وَالمُرَاجَعَةُ الجَدِيدَةُ: صَفَحَاتُكَ الزَّرْقَاءُ، تُرَاجِعُهَا كُلَّ يَوْمٍ.

Audio 2 (partie 4 entière) :
لِنَنْتَقِلِ الْآنَ إِلَى الإِعْدَادَاتِ الأَسَاسِيَّةِ.
تَخْتَارُ طَرِيقَةَ المُرَاجَعَةِ: بِالصَّفَحَاتِ، أَوْ بِالأَحْزَابِ إِذَا كُنْتَ مُتَقَدِّمًا.
وَتَخْتَارُ مُدَّةَ الدَّوْرَةِ، وَهِيَ الوَقْتُ الَّذِي تُرَاجِعُ فِيهِ كُلَّ مَا حَفِظْتَهُ.
وَإِذَا رَاجَعْتَ بِالأَحْزَابِ، يُمْكِنُكَ أَيْضًا أَنْ تَخْتَارَ الكَمِّيَّةَ اليَوْمِيَّةَ، فَيَحْسُبُ التَّطْبِيقُ مُدَّةَ الدَّوْرَةِ تِلْقَائِيًّا.
وَتَخْتَارُ مُدَّةَ بَقَاءِ الصَّفْحَةِ الجَدِيدَةِ زَرْقَاءَ، قَبْلَ أَنْ تَنْتَقِلَ إِلَى المُرَاجَعَةِ القَدِيمَةِ.
وَتَخْتَارُ كَمْ مَرَّةً تُرَاجِعُ صَفَحَاتِكَ الضَّعِيفَةَ.
فِي الإِعْدَادَاتِ الأَسَاسِيَّةِ، تُحَدِّدُ الإِعْدَادَاتِ لِكُلِّ حِفْظِكَ.

Audio 3 :
فِي «الضَّبْطِ سُورَةً بِسُورَةٍ»، هُنَا تُخَصِّصُ مُرَاجَعَتَكَ حَقًّا. لِكُلِّ سُورَةٍ أَوْ جُزْءٍ سَطْرٌ. افْتِرَاضِيًّا، يَرْجِعُ كُلُّ شَيْءٍ مَرَّةً وَاحِدَةً فِي كُلِّ دَوْرَةٍ.
أَتُرِيدُ أَنْ تُرَاجِعَهَا أَكْثَرَ؟ اضْغَطْ عَلَى عَلَامَةِ الزَّائِدِ.
أَتُرِيدُ أَنْ تُرَاجِعَهَا أَقَلَّ؟ اضْغَطْ عَلَى عَلَامَةِ النَّاقِصِ.
أَتُرِيدُ أَنْ تَسْتَبْعِدَهَا مِنْ مُرَاجَعَتِكَ؟ اضْغَطْ عَلَى «إِزَالَة».
وَيُمْكِنُكَ أَيْضًا أَنْ تُعَدِّلَ، سُورَةً سُورَةً، مُرَاجَعَةَ صَفَحَاتِكَ الضَّعِيفَةِ.
تَذَكَّرْ: فِي الإِعْدَادَاتِ الأَسَاسِيَّةِ، سَجَّلْتَ كَمْ مَرَّةً تُرَاجِعُ صَفَحَاتِكَ الضَّعِيفَةَ، فِي كُلِّ حِفْظِكَ.
وَهُنَا تَسْتَطِيعُ التَّخْصِيصَ سُورَةً سُورَةً، لِأَنَّ بَعْضَ الأَجْزَاءِ أَضْعَفُ مِنْ بَعْضٍ.
لِنَأْخُذْ مِثَالَ أُخْتٍ حَفِظَتْ جُزْءَ عَمَّ وَنِصْفَ سُورَةِ البَقَرَةِ. هِيَ تُرِيدُ أَنْ تُرَاجِعَ سُورَةَ البَقَرَةِ أَوَّلًا: تَضْغَطُ عَلَى عَلَامَةِ الزَّائِدِ، فَتُرَاجِعُ السُّورَةَ أَرْبَعَ مَرَّاتٍ فِي كُلِّ دَوْرَةٍ.
وَتَحْتَهُ مُبَاشَرَةً، فِي «الصَّفَحَاتِ الضَّعِيفَةِ»، تَضْغَطُ عَلَى عَلَامَةِ الزَّائِدِ: فَتَرْجِعُ صَفَحَاتُهَا الضَّعِيفَةُ أَرْبَعَ مَرَّاتٍ فِي كُلِّ دَوْرَةٍ، بَدَلَ مَرَّتَيْنِ.
أَمَّا جُزْءُ عَمَّ، فَتُرَاجِعُهُ مَرَّةً وَاحِدَةً فِي كُلِّ دَوْرَةٍ، لَكِنَّهَا تَخْتَارُ أَنْ تُرَاجِعَ سُوَرَهُ الضَّعِيفَةَ ثَلَاثَ مَرَّاتٍ فِي كُلِّ دَوْرَةٍ.
وَتَسْتَبْعِدُ بَعْضَ السُّوَرِ الَّتِي تَعْرِفُهَا مُنْذُ سَنَوَاتٍ، وَتُقَلِّلُ مُرَاجَعَةَ السُّوَرِ الَّتِي تُجِيدُهَا.
هَذِهِ هِيَ «مُرَاجَعَتُنَا»: مُرَاجَعَةٌ تُنَاسِبُكَ.

Audio 4 :
وَفِيهَا أَيْضًا تَبْوِيبَةُ «القُرْآنِ»، لِلْقِرَاءَةِ أَوِ المُرَاجَعَةِ مَعَ القَارِئِ الَّذِي تَخْتَارُهُ، وَتَبْوِيبَةُ «المُتَشَابِهَاتِ»، لِتَجِدَ الآيَاتِ المُتَشَابِهَةَ وَأَنْتَ تَتَصَفَّحُ القُرْآنَ.
وَأَخِيرًا، تَبْوِيبَةُ «الاخْتِبَارِ»: تَخْتَارُ عَلَى مَاذَا يَسْأَلُكَ التَّطْبِيقُ: سُورَةٍ، أَوْ جُزْءٍ، أَوْ حِزْبٍ. يُعْطِيكَ التَّطْبِيقُ آيَةً، وَتَتْلُو أَنْتَ مَا بَعْدَهَا.

## 5. Ce que montrent les vidéos (décisions de Habiba, FR et AR identiques)
- « Choisis une couleur, puis touche la page » : dans Juzz Amma, dans l'ordre, An Nazi'at et 'Abasa en vert, puis At Takwir en orange.
- Fin du suivi par verset : la liste remonte et la carte An Naba (15/40 versets acquis) reste entourée ~4 s (pause ajoutée dans la voix).
- Passage aux réglages : « Modifier » entouré ~2 s avant le clic, puis les réglages restent ~2 à 3 s avant la phrase suivante (pause ajoutée).
- Démo : boucle de 7 jours, réglage fragiles par défaut 2 (`settings.fo=2`). Al Fatiha : +, −, −, Retirer, Remettre. Al Baqara : + ×3 → 4×, Pages fragiles + ×2 → 4× (au lieu de 2). Juzz Amma : « Réglage par défaut pour tout le juzz : 1× », Al Mutaffifin et Al Ghashiyah fragiles + → 3×, retrait d'Al Ikhlas, Al Falaq, An Nas, espacement d'At Takathur et Al 'Asr.
- « Rappelle-toi » : « Réglages principaux » entouré, puis la case « Une page fragile revient ».
- Mutashabihat : on montre directement la page 3 d'Al Baqara avec les versets surlignés (pas l'écran de choix).

## 6. Où sont les fichiers (dépôt IlyasNina/suivi-coran)
- Vidéos en ligne : `aide.mp4`, `aide-ar.mp4` (racine) = `v2/aide.mp4`, `v2/aide-ar.mp4`. Copies : `sauvegardes/videos-finales-1.17.1/`.
- Audios : `sauvegardes/voix-fr-elevenlabs/`, `sauvegardes/voix-ar-elevenlabs/` ; anciennes voix du mari : `sauvegardes/voix-ar-mode-normal/` (p1..p8.ogg, win.json) et l'ancienne vidéo FR dans l'historique git (commit avant 9874f0c).
- Outils : `sauvegardes/outils-videos-hd/scripts/fr/` (p12n.py, p38n.py, remapn.py, caps_main_n.py, render_main_n.py) et `scripts/ar-n/` (part12n.py, part38n.py, timeline_ar.py, renderall_n.py, engine.py, st.py, capgen.py, chunks2.json) ; `scripts/align.py`, `align2.py` (calage des phrases sur les pauses).
- Images de la démo et sous-titres prêts : `outils-videos-hd/etapes/fr-normal-1.17.1/`, `etapes/ar-normal-1.17.1/`, `sous-titres/fr-1.17.1/`, `sous-titres/ar-1.17.1/`.
- Les scripts attendent leur dossier de travail dans `/tmp/hdt` (et `/tmp/hdt/fr`) : recopier `outils-videos-hd` là avant de relancer.

## 7. Reste ouvert
- Option de contact (WhatsApp / e-mail / chat) : pas de réponse de Habiba.
- Vidéos du mode enseignant : non refaites (anciennes voix, anciens écrans).
- Je ne peux pas écouter : les jonctions ancienne voix / nouvelle voix et le calage des sous-titres ont été vérifiés par Habiba (« validé »).
