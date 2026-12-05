"""Convertit les woff2 Fontsource en TTF et ajoute l'espace fine insécable (U+202F)
et le trait d'union U+2010, absents de ces polices (sinon carrés vides dans le PDF)."""
import pathlib, sys
from fontTools.ttLib import TTFont

dossier = pathlib.Path(sys.argv[1])
sortie = dossier / "ttf"
sortie.mkdir(exist_ok=True)
for woff in sorted(dossier.glob("*.woff2")):
    police = TTFont(woff)
    for table in police["cmap"].tables:
        if not table.isUnicode():
            continue
        cmap = table.cmap
        fine = cmap.get(0x2009) or cmap.get(0x0020)
        if fine:
            cmap.setdefault(0x202F, fine)
        if 0x002D in cmap:
            cmap.setdefault(0x2010, cmap[0x002D])
            cmap.setdefault(0x2011, cmap[0x002D])
    police.flavor = None
    police.save(sortie / (woff.stem + ".ttf"))
print(len(list(sortie.glob("*.ttf"))), "polices prêtes dans", sortie)
