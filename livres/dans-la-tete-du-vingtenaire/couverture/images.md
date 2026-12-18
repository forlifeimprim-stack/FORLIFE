# Registre des images de couverture (17/12/2026)

Banque : Freepik, via le connecteur Magnific, filtres « licence gratuite » et « non générée par IA » (toutes marquées non IA). Les photos sources ne sont pas versionnées (dépôt public) : les retélécharger dans /tmp/cv/src/ sous les noms ci-dessous avant de relancer `node rendre.js` (avec NODE_PATH=$(npm root -g)).

| Fichier | Piste | Source | Licence | Crédit à imprimer |
|---|---|---|---|---|
| homme-portrait.jpg | A | https://www.magnific.com/free-photo/vertical-close-up-image-pensive-man-looking-away_7439316.htm | Freepik gratuite, attribution | Photo : Freepik (auteur à relever sur la page) |
| fenetre.jpg | B | https://www.magnific.com/free-photo/young-depressed-adult-home_29973180.htm | idem | idem |
| homme-gris.jpg | C | https://www.magnific.com/free-photo/close-up-portrait-good-looking-serious-african-man-with-healthy-clean-skin-wearing-white-casual-t-shirt-posing-isolated-against-gray-wall-with-copy-space-your-promotional-content_9660785.htm | idem | idem |
| femme.jpg | C | https://www.magnific.com/free-photo/close-up-portrait-attractive-good-looking-young-africa-female-with-curly-haircut_9957229.htm | idem | idem |

Retouches : recadrage, dégradés de couleur, passage en noir et blanc (piste C). Aucune partie d'image générée.

Points ouverts : relire les conditions Freepik du jour pour une couverture de livre vendu (attribution obligatoire en licence gratuite ; la licence Premium la lève). Le choix final se fait sur une piste ; la version imprimeur (300 ppp, fond perdu, dos, plat 4) viendra après.

## Couverture retenue : piste B « La fenêtre » (choix de l'auteur, 18/12/2026)

- Plat 1 : fenetre.jpg (Freepik 29973180), crédit « Photo de couverture : Freepik » imprimé en 4e.
- 4e : auteur-photo.png, reprise du livre « Le cœur des ados » (photo de l'auteur, extraite de « Planifier mon année » p. 106). Bio reprise du même livre.
- Fabrication : `python3 couverture/assembler.py` puis `NODE_PATH=$(npm root -g) node couverture/rendre-finale.js` → plat4.png/pdf et couverture-complete.png/pdf (311 x 216 mm : fond perdu 3 mm, dos provisoire 9 mm à recalculer avec l'imprimeur).
- À faire : ISBN et code-barres, prix éventuel, épaisseur réelle du dos.
