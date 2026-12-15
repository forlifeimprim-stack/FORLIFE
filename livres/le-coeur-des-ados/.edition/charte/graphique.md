# Charte graphique : Le cœur des ados

Charte reprise de « Planifier mon année » (images de référence et PDF de la collection, rendus en image le 15/12/2026) : fond crème, bordeaux, ocre, frise de motifs, Fraunces pour les titres et Garamond pour le texte. La mention « École des Disciples » n'est imprimée nulle part tant que l'auteur ne l'a pas confirmée.

## Format et marges

Format fini 140 × 210 mm (396,85 × 595,28 pt), PDF écran sans fonds perdus ni traits de coupe.

Marges : haut 15 mm, petit fond (intérieur) 20 mm, pied 18 mm, extérieur 15 mm, en miroir pour les pages de gauche et de droite. Justification de 105 × 177 mm. Titre courant posé dans la marge de tête à environ 10 mm du bord, folio dans la marge de pied à environ 13 mm du bord : rien d'important à moins de 5 mm de la coupe.

## Polices

Deux familles libres (licence SIL OFL), téléchargées par `npm pack @fontsource/fraunces @fontsource/eb-garamond`, converties en TTF dans `fabrication/polices/` par `composer.py` :

- EB Garamond (« Garamond Livre ») : texte courant 11 pt, interligne 1,36 ; romain et italique 400, semi-gras 600.
- Fraunces (« Fraunces Livre ») : titres ; 600, 600 italique, 800, 400 italique.

Les sous-ensembles latin de fontsource n'ont ni espace fine insécable (U+202F) ni astérisme (U+2042). `composer.py` les ajoute : U+202F pointe vers l'espace fine U+2009 de Garamond (Fraunces, qui n'en a pas, reçoit une espace vide d'un sixième de cadratin) ; ⁂ est composé de trois astérisques de la police.

## Couleurs

Valeurs RVB utilisées dans le PDF écran, équivalents CMJN à reprendre pour une future impression (conversion indicative, à valider sur épreuve imprimeur) :

| Nom | Usage | RVB | CMJN indicatif |
|---|---|---|---|
| Crème | fond des plats | #F6E9CF | 0 5 18 3 |
| Bordeaux foncé | titres, bandeau des plats | #4A1A17 | 20 85 80 65 |
| Rouge brique | étiquettes, références, ⁂ | #A8322D | 15 90 85 10 |
| Ocre | filets, ondes, frise | #D99A2B | 10 40 90 0 |
| Encre | texte courant | #2B1A17 | 40 70 70 80 |

## Blocs de l'intérieur

- Pages de partie, toujours en page de droite, sans folio ni titre courant : étiquette « Première partie » en petites capitales espacées rouge brique, titre Fraunces 21 pt centré, filet ocre, épigraphe centrée (citation en italique, référence en italique rouge brique), petite frise en bas. La page suivante, blanche, précède le chapitre qui s'ouvre sur la page de droite suivante.
- Ouverture de chapitre, en page de droite : « Chapitre 1 » en petites capitales espacées rouge brique, titre Fraunces 19 pt bordeaux, filet fin. Pas de titre courant sur la page d'ouverture, folio conservé. Prologue, introduction, épilogue et annexe suivent le même gabarit.
- Voix de l'ado (paragraphes entre le titre du chapitre et le premier ⁂) : italique, sans retrait, filet ocre vertical à gauche. Le style est posé par la composition, le texte n'est pas modifié.
- Intertitres ### : Fraunces 11,5 pt bordeaux, jamais seuls en bas de page.
- Séparateur ⁂ centré, rouge brique, 4,5 mm d'air de part et d'autre.
- Paragraphes : retrait de 1,2 em, sans retrait après un titre, un ⁂ ou un bloc. Coupures françaises (« hyphens: auto », trait d'union U+002D), au moins 3 lettres de part et d'autre.
- Annexe « Que lire quand… » : texte en drapeau, titres de situation en Fraunces semi-gras bordeaux, références à la ligne, conseils en italique, rubriques (« Pour l'ado », « Pour le parent », « Où trouver de l'aide en Côte d'Ivoire ») en petites capitales sur filet ocre.
- Titres courants : à gauche « Le cœur des ados » en petites capitales rouge brique, à droite le titre du chapitre en italique ; folios en pied, côté extérieur. Pages blanches sans folio.
- Fin de chapitre : quand la dernière page n'aurait que quelques lignes, `composer.py` resserre légèrement l'approche de ce chapitre (au plus 0,07 em sur les espaces) pour la supprimer.

## Couverture

Plat 1 : fond crème ; illustration dessinée pour ce livre (cœur rouge en deux tons, buste d'ado crème avec casque ocre, ondes de voix ocre de part et d'autre, tracé de battement bordeaux) ; titre « Le cœur » Fraunces 800 bordeaux et « des ados » Fraunces italique rouge brique ; sous-titre dans une pastille bordeaux ; frise ; bandeau bordeaux avec le nom de l'auteur en capitales espacées. Test de lisibilité en vignette de 200 px : titre lisible, en couleur et en niveaux de gris (`sortie/apercus/vignette-plat1-200px.png`).

Plat 4 : « À propos du livre », accroche, texte de présentation, verset de Proverbes 4.23, frise, bandeau bordeaux avec la photo de l'auteur cerclée d'ocre et sa biographie. Ni code-barres ni prix (ISBN non attribué).

Sources : `couverture/plat1.html`, `couverture/plat4.html`, `couverture/illustration-coeur.svg`, `couverture/frise.svg`.
