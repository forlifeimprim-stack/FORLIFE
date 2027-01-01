# Voyageur sur terre (BD, 32 pages A4)
- `src/scenario.py` : scénario et bulles des planches 4 à 24, écrit `src/planches.json` (planches 1 à 3 : directement dans le JSON) ; `src/album.html` : pages de début et de fin.
- Dessins Magnific : `orig/` (bruts), retouchés par `src/retouche.py` vers `brut/`, agrandis par `src/hd.py` (Real-ESRGAN) vers `hd/` (non versionné, à refaire : environ 1 min par image).
- `NODE_PATH=$(npm root -g) node src/build.js album` : PDF de lecture ; `… build.js imprimeur` : intérieur avec fond perdu de 3 mm ; `… src/couverture.js` : couverture à plat 426 × 303 mm.
- À compléter : ISBN, dépôt légal ; dédicace et prière à valider par l'auteur.
