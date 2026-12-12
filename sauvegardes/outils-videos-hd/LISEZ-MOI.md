# Outils des vidéos d'aide HD (12/12/2026, version 1.16.18)

Tout ce qui a servi à fabriquer les 4 vidéos d'aide HD 1080×1920 en ligne :
- `aide.mp4` (français, mode normal, 3 min 55)
- `aide-enseignant.mp4` (français, mode enseignant, 3 min 45)
- `aide-ar.mp4` (arabe, mode normal, 5 min 2)
- `aide-enseignant-ar.mp4` (arabe, mode enseignant, 4 min 48)

Les vidéos finales sont à la racine du site (et dans `v2/`), avec leurs affiches `*-poster.jpg`.

## Dossiers
- `scripts/` : moteur et scripts d'enregistrement.
  - `engine.py` : moteur (Playwright, images clés 900×1380 dans un cadre 1080×1920, curseur, rond gris au clic, cadre bleu, fondus, `burst` = animation filmée au ralenti, `frame` = image unique, sous-titres, encodage ffmpeg crf 15). Dans `fonts()`, le chemin `FNT` doit pointer vers le dossier `polices/` (structure @fontsource).
  - `st.py` : données de démonstration (profil Amina, date lundi 7/12/2026).
  - `part12.py`, `part38.py` + `renderall.py` : vidéo arabe mode normal.
  - `cap_ar.html`, `cap_fr.html`, `capgen.py` : fabrication des sous-titres (Tajawal 500 en arabe, Hanken Grotesk 600 en français).
  - `en/` : vidéo arabe mode enseignant (`rec_en.py`, `render_en.py`, `st_en.py`).
  - `fr/` : vidéos françaises. `conv.py` génère `p12.py`, `p38.py`, `rec_en_fr.py` à partir des scripts arabes (traduction des libellés + recalage du temps avec `remap.py` / `remap_en.py`). Textes des sous-titres : `caps_main.py`, `caps_en.py`. `fix38.py` corrige 3 instants dans la vidéo française normale. Rendu : `render_main.py`, `render_en.py`.
  - `news/`, `kahf/` : maquettes « Les nouveautés » et cercle Al Kahf.
- `audio/` : voix arabes découpées (p7a/p7b, t1–t3 pour le Test) et voix françaises d'origine (`voix-fr-*-originale.m4a`). Les enregistrements arabes bruts sont dans `../voix-ar-mode-normal/` et `../voix-ar-mode-enseignant/`.
- `sous-titres/` : images des sous-titres (arabe, arabe enseignant, français).
- `polices/` : polices locales (Tajawal, Hanken Grotesk, Scheherazade New, Bricolage Grotesque).
- `etapes/` : dernières images clés enregistrées pour chaque vidéo.

## Pour refaire une vidéo
1. Lancer un serveur local depuis la racine du dépôt (les scripts ouvrent `http://localhost:PORT/v2/index.html`).
2. Remettre les scripts dans `/tmp/hdt` (les chemins sont écrits en dur), les polices dans `/tmp/fnt/node_modules/@fontsource/`.
3. Enregistrer (part12/part38, en/rec_en, puis `python3 -c "import sys;sys.path.insert(0,'/tmp/hdt/fr');import conv;conv.all_fr()"` et fr/p12, fr/p38, fr/rec_en_fr), puis faire le rendu.
4. Vidéo française enseignant : après le rendu, couper la pause muette de 191,4 s à 198,4 s (ffmpeg select/aselect, crf 15).
5. Copier dans la racine et `v2/`, augmenter `?v=` et la durée dans `helpHTML()`.
