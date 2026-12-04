# Rapport T32 : chapitre 13, recomposition, couverture et livre complet

Affoué (maquette et couverture), 4 décembre 2026.

## STATUT

TERMINÉ. L'intérieur fait 240 pages, soit 15 cahiers de 16 : 233 pages de texte, puis 7 pages blanches. Le dos mesure 13,50 mm (240 ÷ 2 × 0,1125). Le contrôle de Salif ne relève aucun échec, ni sur l'intérieur ni sur la couverture. Le livre complet à lire à l'écran fait 242 pages.

## RÉSUMÉ

- Chapitre 13. `manuscrit/14b-ch13-accomplissement-corrige.md` est pris dans l'ordre, entre `14-ch12` et `15-conclusion`, puisque « 14- » précède « 14b- » dans l'ordre alphabétique. La table des matières affiche « 13 De l'appel à l'accomplissement … 195 ». Les chapitres sont bien numérotés de 1 à 13, la conclusion commence page 209 et les annexes page 215.
- Tableau de synthèse à trois colonnes. Le texte et le balisage n'ont pas été touchés. `composer.py` pose désormais sur chaque tableau une classe `colonnes-N` selon son nombre de colonnes. La CSS donne au cas « tableau-ordre » à trois colonnes des largeurs de 36, 40 et 24 %, et interdit la césure dans la colonne des références.
- Couverture piste C régénérée pour 240 pages : dos de 13,50 mm, largeur de 299,50 mm.
- Le script de couverture enregistre aussi `couverture/couverture-gabarit-ecran.pdf`, en RVB, pour la lecture à l'écran.
- Nouvel outil `outils/livre_complet.py`. Il insère dans `interieur-ecran.pdf` le plat 1 en première page et le plat 4 en dernière, découpés à 140 × 210 mm dans le gabarit RVB. Il écrit `sortie/livre-complet-jeremie.pdf`. Comme les plats sont insérés dans l'intérieur, les signets et les liens de la table des matières restent valides.

## FICHIERS

- `sortie/interieur.pdf` (SHA-256 99c5e80a3d65c1c789557d0960fe2335c44b282bcbe47e45375181fac5dcf72e) et `sortie/interieur-ecran.pdf`.
- `sortie/livre-complet-jeremie.pdf` (SHA-256 181d771314adea414f53f3203ed9f3a015e9447c4ae0be413dd124020383eb5f).
- `couverture/couverture-gabarit.pdf` (SHA-256 d1cc31bda87c7a18379628ad4c9becdc8155cd6accaa05707088ea3999ee40f2), avec `couverture-gabarit-ecran.pdf`, `couverture-gabarit.png`, `couverture-gabarit-reperes.png`, `piste-C.pdf`, `piste-C.png`, la vignette et `plat1-epub.jpg`.
- `outils/composer.py` (classe `colonnes-N`), `charte/interieur.css` (règle à trois colonnes), `couverture/generer_couverture.py` (gabarit RVB), `outils/livre_complet.py` (nouveau).

## VÉRIFICATIONS

Intérieur :

- `python3 outils/composer.py --cahier 16` : 240 pages pour chacun des deux PDF.
- `python3 fabrication/controle_pdf.py interieur sortie/interieur.pdf --cahier 16` :
  - boîtes conformes sur 240 pages (coupe 140 × 210 mm, fonds perdus 3 mm) ;
  - texte en noir seul ;
  - 9 polices incorporées ;
  - 0 échec, 1 point à voir : les gris de la carte et de la frise, comme avant.
- `pdffonts` : 9 polices, toutes incorporées. Seulement EB-Garamond-Livre et Alegreya-Sans, aucune police de secours.
- Marques restantes : 16 « À COMPLÉTER » et 28 « À VÉRIFIER », inchangées depuis T25.

Couverture :

- `controle_pdf.py couverture couverture/couverture-gabarit.pdf --dos 13.5` : coupe de 293,5 × 210 mm, fonds perdus de 3 mm, ni RVB ni noir enrichi, 9 polices incorporées. 0 échec, 0 point à voir.
- `controle_pdf.py couverture couverture/piste-C.pdf` : 5 polices incorporées, 0 échec.

Livre complet :

- `outils/livre_complet.py` puis pikepdf :
  - 242 pages, toutes de 140,0 × 210,0 mm ;
  - 18 signets de premier niveau ;
  - liens de la table des matières actifs (destination « avant-propos » vérifiée) ;
  - `pdffonts` : polices de la couverture (Barlow Condensed, Fraunces, EB Garamond Livre, Alegreya Sans) et de l'intérieur, toutes incorporées.

Pages regardées :

- intérieur : table des matières (5), ouverture du chapitre 13 (195), encadré sur les six verbes hébreux (201 : ṭ et ʻ bien rendus), tableau de synthèse (205) et suite du chapitre (206) ;
- livre complet : pages 1 (plat 1), 2 (faux-titre), 6 (table) et 242 (plat 4).

## HYPOTHÈSES

- Le dos est calculé sur 240 pages, blanches comprises, en offset 90 g de main 1,25. La valeur de l'imprimeur primera (`--dos`).
- Dans le livre complet, les plats sont en RVB, tels qu'à l'écran. Ce fichier sert à la lecture, pas à l'impression.

## POINTS OUVERTS ET RISQUES

- Le livre passe de 224 à 240 pages (+16 pages, un cahier). Salif doit mettre à jour le coût de revient et demander le dos à l'imprimeur.
- Les 7 pages blanches finales pourront servir aux crédits d'images ou à une page de notes.
- Il faut relancer `outils/livre_complet.py` après chaque nouvelle composition ou nouvelle couverture.
- Les marques « À COMPLÉTER » et « À VÉRIFIER » bloquent toujours le BAT.

## PART GÉNÉRÉE PAR IA

Aucun texte nouveau de ma part. Le chapitre 13 a été rédigé par l'équipe et relu par Amenan.

## SUITE PROPOSÉE

1. Salif : coût de revient pour 240 pages et dos de l'imprimeur.
2. Amenan : épreuves du chapitre 13 dans le PDF composé (pages 195 à 208).
