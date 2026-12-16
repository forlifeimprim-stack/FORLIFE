# T05 : piste B de couverture (Affoué)

## STATUT

TERMINÉ. `python3 fabrication/composer.py --piste b` produit `sortie/le-coeur-des-ados-lecture-piste-b.pdf`, 150 pages, avec les plats de la piste B. La piste A et le PDF du livre n'ont pas bougé.

## RÉSUMÉ

La piste B part de la fin du prologue (« Le soir, quand tu passes devant ma porte, maman, frappe », « derrière la porte. Mon cœur bat »). La scène se passe dans la chambre, dans la pénombre : un garçon assis par terre, vu de dos, regarde la porte entrouverte. Un rai de lumière crème et ocre s'étale sur le sol jusqu'à lui, la main d'un parent tient le chant de la porte, et la lettre pliée en quatre, marquée d'un cœur rouge, est posée dans la lumière. Le cœur devient un détail du récit au lieu d'être le motif central de la piste A.

La composition inverse celle de la piste A : fond bordeaux sur toute la hauteur, titre en haut (« Le cœur » en Fraunces 800 crème, « des ados » en Fraunces italique ocre), sous-titre dans une pastille ocre, illustration pleine largeur, frise, puis un bandeau bordeaux plus sombre avec le nom de l'auteur. Polices, couleurs et frise restent celles de la charte. Le seul ton ajouté est un bordeaux très sombre (#2B0E0C pour le bandeau et la porte, #3A1310 pour le sol), dérivé du bordeaux de la charte. Les personnages sont représentés avec une peau brun foncé et des cheveux crépus coupés court.

Le fond sombre du plat 1 appelait un plat 4 assorti : `plat4-piste-b.html` reprend mot pour mot le texte, le verset et la biographie de `plat4.html`. Seules les couleurs changent : fond bordeaux, texte crème, accroche et référence en ocre, bandeau de l'auteur en bordeaux sombre.

Il y a eu trois essais. Le premier avait une tête trop étroite et une chevelure qui ressemblait à un bonnet. Le deuxième a corrigé la tête, les épaules, la poignée de porte cachée par la main et un trait ocre qui ressemblait au fil d'un casque. Le troisième a ajouté un liseré de lumière sur le côté droit de la tête, qui se perdait sur le mur en niveaux de gris, et a supprimé un pouce mal dessiné.

## FICHIERS

- `couverture/illustration-piste-b.svg` (nouveau, dessiné en aplats)
- `couverture/plat1-piste-b.html`, `couverture/plat1-piste-b.pdf` (140 × 210 mm)
- `couverture/plat4-piste-b.html`, `couverture/plat4-piste-b.pdf` (140 × 210 mm)
- `fabrication/composer.py` : option `--piste {a,b}`, `a` par défaut. Copie de la version précédente : `/tmp/affoue-t05/composer-avant-T05.py` (temporaire).
- `sortie/le-coeur-des-ados-lecture-piste-b.pdf`
- `sortie/apercus/piste-b-plat1.png` (120 ppp), `vignette-piste-b-200px.png`, `vignette-piste-b-200px-gris.png`, `pistes-a-b.png` (planche A et B côte à côte)
- Régénérés à l'identique par le script : `fabrication/interieur.html` et `fabrication/interieur.pdf` (fichiers intermédiaires, même manuscrit).

## VÉRIFICATIONS

- `pdfinfo sortie/le-coeur-des-ados-lecture-piste-b.pdf` : 150 pages, toutes en 396.85 × 595.276 pt. Page 1 : plat 1 piste B ; page 150 : plat 4 piste B (contrôlé par `pdftotext` et en image).
- `pdffonts` : 6 polices, toutes Garamond Livre ou Fraunces Livre, toutes incorporées en sous-ensemble.
- `pdftotext | grep -c '[—–]'` : 0.
- `md5sum -c` avant et après : `sortie/le-coeur-des-ados-lecture.pdf`, `couverture/plat1.*`, `couverture/plat4.*` et `illustration-coeur.svg` inchangés.
- Comportement par défaut : `composer.py --help` affiche `--piste {a,b}` avec `a` par défaut, et `PISTES["a"]` pointe toujours vers `plat1`, `plat4` et `sortie/le-coeur-des-ados-lecture.pdf`. Le mode par défaut n'a pas été relancé, pour ne pas réécrire le PDF du livre.
- `diff plat4.html plat4-piste-b.html` : seules la balise title et six valeurs de couleur diffèrent ; aucun mot du texte ni de la biographie n'a changé.
- Images regardées : planche A et B, plat 1 B à 120 ppp, gros plans à 200 ppp de la tête et de la main, vignettes de 200 px. En vignette, le titre reste lisible en couleur et en gris (crème sur bordeaux très contrasté ; « des ados » ocre devient gris moyen sur fond sombre, encore lisible). Le sous-titre est petit en vignette, comme sur la piste A.

## HYPOTHÈSES

- L'ado est un garçon, comme le narrateur du prologue (« Je ne suis pas ingrat »). La main est celle de la mère, d'après la lettre (« quand tu passes devant ma porte, maman, frappe »), mais rien dans le dessin n'impose qu'il s'agisse d'elle.
- La lettre est montrée fermée : elle n'a jamais été donnée.
- Pour le gris, la vignette est une simple conversion en niveaux de gris (ImageMagick `-colorspace Gray`), comme pour la piste A.

## POINTS OUVERTS ET RISQUES

- Le fond bordeaux sur toute la surface demandera, pour l'impression, une épreuve couleur : les aplats sombres en CMJN peuvent foncer ou virer au brun. Les valeurs CMJN de la charte restent indicatives.
- La main du parent est stylisée (quatre doigts en aplats). Elle se lit bien à taille réelle, mais devient un petit détail en vignette. Si l'auteur veut que le lien parent et enfant se voie au premier coup d'œil, on peut agrandir la porte et la main.
- `charte/graphique.md` décrit seulement la piste A. Je la mettrai à jour quand l'auteur aura choisi.

## PART GÉNÉRÉE PAR IA

- `couverture/illustration-piste-b.svg`, dessinée en SVG par l'agent. C'est une image créée par IA : si la piste B est retenue, elle est à déclarer comme telle aux plateformes. Aucun texte nouveau : le plat 4 B reprend le texte déjà déclaré en T02.

## SUITE PROPOSÉE

Montrer à l'auteur `sortie/apercus/pistes-a-b.png` et, s'il veut feuilleter, les deux PDF de lecture. Selon son choix : garder la piste A sans rien changer, ou retenir la piste B. Dans ce cas, je ferai de `b` la valeur par défaut de `composer.py` (ou je renommerai les fichiers) et je mettrai à jour la charte graphique.
