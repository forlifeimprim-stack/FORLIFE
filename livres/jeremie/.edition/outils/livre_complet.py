#!/usr/bin/env python3
"""Livre complet pour la lecture à l'écran : plat 1, intérieur écran, plat 4, en pages de 140 × 210 mm.

  python3 outils/livre_complet.py
      lit couverture/couverture-gabarit-ecran.pdf et sortie/interieur-ecran.pdf,
      écrit sortie/livre-complet-jeremie.pdf

Les plats sont découpés dans le gabarit RVB produit par couverture/generer_couverture.py : la largeur du
dos se déduit de la largeur du gabarit. Relancer après chaque nouvelle composition et chaque nouvelle couverture.
"""
from pathlib import Path

import pikepdf

EDITION = Path(__file__).resolve().parent.parent
GABARIT = EDITION / "couverture" / "couverture-gabarit-ecran.pdf"
INTERIEUR = EDITION / "sortie" / "interieur-ecran.pdf"
CIBLE = EDITION / "sortie" / "livre-complet-jeremie.pdf"
MM = 72 / 25.4
FORMAT_L, FORMAT_H, FONDS_PERDUS = 140.0, 210.0, 3.0


def plat(gabarit, gauche_mm):
    """Copie de la page du gabarit recadrée sur 140 × 210 mm à partir de gauche_mm (fonds perdus compris)."""
    page = gabarit.pages[0]
    hauteur = float(page.MediaBox[3])
    boite = pikepdf.Array([gauche_mm * MM, FONDS_PERDUS * MM, (gauche_mm + FORMAT_L) * MM, hauteur - FONDS_PERDUS * MM])
    copie = pikepdf.Dictionary(page.obj.copy())
    for nom in ("/MediaBox", "/CropBox", "/BleedBox", "/TrimBox"):
        copie[nom] = boite
    return pikepdf.Page(copie)


def main():
    # On part de l'intérieur et on y insère les plats : signets et liens de la table restent valides.
    with pikepdf.open(GABARIT) as gabarit, pikepdf.open(INTERIEUR) as livre:
        largeur_mm = float(gabarit.pages[0].MediaBox[2]) / MM
        dos = largeur_mm - 2 * FORMAT_L - 2 * FONDS_PERDUS
        gabarit.pages.append(plat(gabarit, FONDS_PERDUS + FORMAT_L + dos))   # plat 1
        gabarit.pages.append(plat(gabarit, FONDS_PERDUS))                    # plat 4
        livre.pages.insert(0, gabarit.pages[1])
        livre.pages.append(gabarit.pages[2])
        livre.save(CIBLE)
        print(f"{CIBLE.relative_to(EDITION)} : {len(livre.pages)} pages, dos du gabarit {dos:.2f} mm")


if __name__ == "__main__":
    main()
