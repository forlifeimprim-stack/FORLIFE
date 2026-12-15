# T02 : charte, couverture et composition du PDF unique (Affoué)

## STATUT

TERMINÉ. `python3 fabrication/composer.py` produit `sortie/le-coeur-des-ados-lecture.pdf`, 150 pages : plat 1 en page 1, plat 4 en page 150.

## RÉSUMÉ

La charte reprend « Planifier mon année » : crème, bordeaux, ocre, frise, Fraunces et EB Garamond, format 140 × 210 mm. Elle est décrite dans `charte/graphique.md` et appliquée par `charte/interieur.css`. La couverture suit une seule piste : un cœur rouge avec un buste d'ado crème portant un casque, entouré d'ondes de voix et posé sur un tracé de battement. Le plat 4 reprend la mise en page de la collection.

Le script détecte seul les parties, chapitres et pièces, puis les place en page de droite, avec une blanche sans folio quand il le faut. La page de partie a sa propre page de droite, et le chapitre s'ouvre sur la page de droite suivante. Le sommaire est calculé par WeasyPrint et ses liens fonctionnent. Le PDF porte des signets et des numéros de page logiques (« Couverture », 1 à 148, « Quatrième de couverture »).

Pendant le travail, Amenan a déposé les 22 fichiers `-corrige.md` (vers 18 h 40). Les premiers essais ont tourné sur les originaux. Le PDF final est composé sur les fichiers corrigés, comme le prévoit le script. Leur structure (titres, épigraphes, ⁂) est identique à celle des originaux : seules la typographie et les corrections changent.

## FICHIERS

- `charte/graphique.md`, `charte/interieur.css`
- `couverture/plat1.html`, `couverture/plat4.html`, `couverture/illustration-coeur.svg`, `couverture/frise.svg`, `couverture/auteur-photo.png` (copie), `couverture/plat1.pdf`, `couverture/plat4.pdf`
- `fabrication/composer.py`, `fabrication/polices/*.ttf` (générés), `fabrication/interieur.html` et `interieur.pdf` (intermédiaires)
- `sortie/le-coeur-des-ados-lecture.pdf`
- `sortie/apercus/` : 14 pages à 60 dpi (plat 1, titre, mentions, sommaire, prologue, parties 1 et 3, chapitres 1 et 5, pages courantes recto et verso, annexe sur deux pages, plat 4) et `vignette-plat1-200px.png`

## VÉRIFICATIONS

- `pdfinfo` : 150 pages, toutes en 396.85 × 595.276 pt.
- `pdffonts` : 7 polices (Garamond Livre et Fraunces Livre), toutes incorporées en sous-ensemble, aucune police de secours.
- `pdftotext | grep -c '[—–]'` : 0.
- Sommaire : 27 entrées. Chaque numéro a été contrôlé par script contre le texte de la page correspondante : 27 sur 27 justes.
- ⁂ : 39 dans le PDF, 39 dans le manuscrit, glyphe bien rendu (contrôlé à 200 dpi).
- Coupures : faites avec le trait d'union U+002D.
- Titres seuls en bas de page : aucun (contrôle par script sur les intertitres).
- Fins de chapitre courtes : le script resserre automatiquement les chapitres 3, 4, 11, 12 et 14. Il ne reste aucune dernière page de moins de 6 lignes de texte.
- Aperçus regardés : plat 1, mentions, sommaire, parties, débuts de chapitre, pages courantes, annexe, plat 4. Vignette de 200 px regardée en couleur et en gris : le titre reste lisible.
- Plat 4 : texte de présentation de 139 mots.

## HYPOTHÈSES

- La pagination de l'intérieur commence au faux-titre (page 1, recto). Le plat 1 n'est pas numéroté. Une blanche (page 148) termine l'intérieur sur une page de gauche, avant le plat 4. Il n'y a pas de deuxième ni de troisième de couverture.
- Les marges « 15, 20, 18, 15 » sont lues ainsi : tête 15 mm, petit fond 20 mm, pied 18 mm, extérieur 15 mm.
- Le texte en voix d'ado placé au début de chaque chapitre (avant le premier ⁂) est en romain dans le manuscrit. L'italique avec filet ocre vient seulement de la composition.
- Les références des épigraphes sont en italique rouge brique. Celle du plat 4 est en capitales espacées, comme sur la 4e de la collection.
- Biographie reprise mot pour mot, avec l'apostrophe typographique (’) utilisée dans tout le livre.
- Les valeurs CMJN de la charte sont indicatives. Le PDF de lecture est en RVB.
- La page de titre ne porte pas de nom d'éditeur (édition à compte d'auteur, non confirmée).

## POINTS OUVERTS ET RISQUES

- L'accord de Bibli'O pour la NFC reste à demander avant toute diffusion commerciale (voir fiche projet). La mention de copyright est imprimée.
- L'accroche du plat 4 cite le prologue (« Mon cœur bat. Est-ce que vous l'entendez ? »). Le verset de Proverbes 4.23 est repris de la tâche : Amenan doit vérifier sa conformité à la NFC.
- La photo de l'auteur (320 × 320 px, niveaux de gris) suffit pour l'écran, pas pour une impression.
- Si Amenan modifie encore les fichiers corrigés, il suffit de relancer le script. Le sommaire et les resserrements se recalculent seuls.

## PART GÉNÉRÉE PAR IA

- Texte de présentation du plat 4 (139 mots, de « Une lettre a été trouvée » à « sous le même toit »), rédigé par l'agent d'après le prologue, l'introduction et la fiche projet. À faire valider par l'auteur.
- Illustration du plat 1 (`illustration-coeur.svg`) et frise (`frise.svg`), dessinées en SVG par l'agent. Ce sont des images créées par IA, à déclarer comme telles aux plateformes.

## SUITE PROPOSÉE

Faire valider par l'auteur la couverture et le texte du plat 4. Lancer ensuite T03 (épreuves, Amenan) sur `sortie/le-coeur-des-ados-lecture.pdf`. Les corrections d'épreuves iront dans les fichiers `-corrige.md`, jamais dans le PDF.
