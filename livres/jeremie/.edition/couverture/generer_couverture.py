#!/usr/bin/env python3
"""Couverture de « La vie et le ministère prophétique du prophète Jérémie » : deux pistes de plat 1,
gabarit complet (plat 4, dos, plat 1) et image de couverture pour l'EPUB.

  python3 couverture/generer_couverture.py                          # 160 pages, offset 90 g, main 1,25, piste A
  python3 couverture/generer_couverture.py --pages 176 --main 1.3   # recalcul du dos sur la pagination réelle
  python3 couverture/generer_couverture.py --dos 10.4               # dos mesuré par l'imprimeur (prime sur le calcul)
  python3 couverture/generer_couverture.py --piste B                # gabarit et EPUB de la piste B
  python3 couverture/generer_couverture.py --pages 176 --piste C    # piste C « Arracher et planter » (retenue)

Lancer depuis n'importe où ; les chemins partent de `.edition/`. Sorties dans `couverture/` :
piste-A.pdf, piste-B.pdf (plat 1 seul, CMJN, 146 × 216 mm), piste-*.png (rendu RVB),
piste-*-vignette-200.png, couverture-gabarit.pdf (CMJN), couverture-gabarit.png,
couverture-gabarit-reperes.png (coupe, plis, sécurité : repères d'écran, absents du PDF), plat1-epub.jpg.

Textes : titre, sous-titre, auteur, éditeur et biographie viennent de `livre.yaml` ; accroche,
présentation et mentions de la quatrième viennent de `couverture/quatrieme.md`. On corrige là, puis on relance.

Couleurs : le PDF imprimeur est en CMJN. Le texte est écrit en `device-cmyk()` ; les SVG de Kouamé,
que WeasyPrint 70 écrit en RVB, sont repassés en CMJN après coup avec les valeurs estimées de
`charte/illustration.md`. Une couleur hors palette arrête le script. Les aperçus PNG et l'image EPUB
viennent d'un rendu RVB du même document : poppler convertit le CMJN sans profil et fausserait les teintes.
"""
import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import pikepdf
import yaml
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw
from weasyprint import CSS, HTML
from weasyprint.text.fonts import FontConfiguration

EDITION = Path(__file__).resolve().parent.parent
COUVERTURE = EDITION / "couverture"
IMAGES = EDITION / "images"
POLICES = EDITION / "outils" / "ressources" / "polices"

sys.dont_write_bytecode = True  # ne rien écrire dans outils/, dossier partagé
sys.path.insert(0, str(EDITION / "outils"))
from composer import FAMILLES, polices_corrigees  # noqa: E402  (même correction des polices que l'intérieur)

# Piste C (Figma, Akissi, 14 novembre 2026) : Barlow Condensed et Fraunces, polices libres (OFL), Fontsource 5.3.0.
FAMILLES_COUVERTURE = {
    **FAMILLES,
    "Barlow Condensed": ("barlow-condensed", "barlow-condensed-{sous_ensemble}-{graisse}-{style}.woff2", ("latin",),
                         [(500, "normal"), (600, "normal"), (700, "normal"), (900, "normal")]),
    "Fraunces": ("fraunces", "fraunces-{sous_ensemble}-{graisse}-{style}.woff2", ("latin", "latin-ext"),
                 [(400, "normal"), (400, "italic"), (600, "normal")]),
}

FORMAT_L, FORMAT_H = 140.0, 210.0
FONDS_PERDUS = 3.0
SECURITE = 5.0          # rien d'important à moins de 5 mm de la coupe
SECURITE_DOS = 1.5      # marge du texte de chaque côté du dos (fiche de Salif)
DOS_MIN_TEXTE = 6.0     # en dessous, le dos ne porte pas de texte
MM = 72 / 25.4

# Palette de Kouamé (charte/illustration.md) : hexadécimal pour l'écran, CMJN estimé pour l'impression.
PALETTE = {
    "indigo": ("#1E2B47", (90, 75, 35, 45)),
    "mauve": ("#5B5378", (70, 65, 25, 15)),
    "abricot": ("#E59B5E", (5, 45, 70, 0)),
    "sable": ("#F3D9B1", (3, 15, 32, 0)),
    "ecorce": ("#2E211B", (50, 65, 70, 75)),
    "amande": ("#FAF0EA", (0, 5, 6, 0)),
    "carmin": ("#B4475C", (20, 80, 50, 8)),
    "blanc": ("#FFFFFF", (0, 0, 0, 0)),
    # Piste C, relevées sur couverture/figma-piste-C-apercu.png ; CMJN estimé, à confirmer sur épreuve.
    "encre": ("#16202E", (85, 70, 45, 55)),
    "creme": ("#EFE3C8", (5, 10, 25, 0)),
    "or": ("#E2B85C", (10, 28, 75, 0)),
    "ardoise": ("#676A68", (55, 42, 45, 25)),
    "rouille": ("#9C4A33", (20, 75, 80, 15)),
    "rouille-fonce": ("#7A4031", (30, 75, 80, 35)),
    "petale": ("#F7E9E3", (2, 8, 8, 0)),
    "rameau": ("#8A5A44", (35, 60, 70, 25)),
    "noir": ("#000000", (0, 0, 0, 100)),
}

# Couleurs des textes et des fonds selon la piste : A sur l'indigo de l'illustration, B sur le sable.
THEMES = {
    "A": {"fond": "indigo", "titre": "sable", "texte": "amande", "accent": "carmin", "discret": "sable"},
    "B": {"fond": "sable", "titre": "indigo", "texte": "indigo", "accent": "carmin", "discret": "indigo"},
}

# Bords supérieurs des collines de couverture-amandier.svg (Kouamé), repris pour prolonger le paysage.
COLLINE_MAUVE = [(0, 167), (30, 163), (60, 163.5), (90, 163.8), (115, 164), (132, 166), (146, 168)]
COLLINE_INDIGO = [(0, 180), (40, 172), (95, 175), (146, 171)]

# Code-barres EAN-13 à 100 % : 37,29 × 25,93 mm, zones de silence et chiffres compris (norme GS1).
EAN_L, EAN_H = 37.29, 25.93
EAN_GRANDISSEMENT = 0.85


def couleur(nom, impression):
    hexa, (c, m, j, n) = PALETTE[nom]
    return f"device-cmyk({c / 100:g} {m / 100:g} {j / 100:g} {n / 100:g})" if impression else hexa


# ---------- Textes ----------

def lire_quatrieme():
    texte = (COUVERTURE / "quatrieme.md").read_text(encoding="utf-8")
    sections = {}
    for bloc in re.split(r"^## ", texte, flags=re.M)[1:]:
        titre, _, corps = bloc.partition("\n")
        sections[titre.strip()] = corps.strip()
    accroche = [ligne.lstrip("> ").rstrip("\\").strip() for ligne in sections["Accroche"].splitlines()]
    reference = accroche[-1]
    vers = [ligne for ligne in accroche[:-1] if ligne]
    paragraphes = [p.strip() for p in sections["Présentation"].split("\n\n") if p.strip()]
    mentions = dict(ligne.split(" : ", 1) for ligne in sections["Mentions"].splitlines() if " : " in ligne)
    return {"vers": vers, "reference": reference, "paragraphes": paragraphes, "mentions": mentions}


def insecables(texte):
    """Espaces françaises de la charte : fine avant ; ! ?, insécable avant : et dans les guillemets."""
    texte = re.sub(r" ([;!?])", "\u202f\\1", texte)
    texte = re.sub(r" :", "\u00a0:", texte)
    texte = texte.replace("« ", "«\u202f").replace(" »", "\u202f»")
    texte = re.sub(r"(\d) (av\.)", "\\1\u00a0\\2", texte)
    return texte.replace("'", "\u2019")


def echapper(texte):
    return texte.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def couper_titre(mots):
    """Coupe la partie haute du titre en deux lignes de longueurs voisines."""
    meilleure = min(range(1, len(mots)), key=lambda i: max(len(" ".join(mots[:i])), len(" ".join(mots[i:]))))
    return " ".join(mots[:meilleure]), " ".join(mots[meilleure:])


# ---------- Mesures ----------

def largeur_texte_mm(texte, fichier_police, corps_pt, interlettrage_em=0.0):
    police = TTFont(fichier_police)
    table, avances = police.getBestCmap(), police["hmtx"].metrics
    unites = sum(avances[table.get(ord(c), ".notdef")][0] for c in texte)
    em = police["head"].unitsPerEm
    return (unites / em + interlettrage_em * len(texte)) * corps_pt / MM


def courbe(points, pas=0.5):
    """Échantillonne les bords de colline (Bézier cubiques en suite de points de contrôle)."""
    resultat = []
    for i in range(0, len(points) - 1, 3):
        p0, p1, p2, p3 = points[i:i + 4]
        n = int((p3[0] - p0[0]) / pas) + 1
        for k in range(n + 1):
            t = k / n
            a, b, c, d = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t ** 2, t ** 3
            resultat.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0],
                             a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return resultat


def hauteur_a(points, x):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return points[-1][1]


# ---------- Illustrations ----------

def contenu_svg(fichier):
    texte = fichier.read_text(encoding="utf-8")
    interieur = texte[texte.index(">", texte.index("<svg")) + 1:texte.rindex("</svg>")]
    return re.sub(r"<(title|desc)>.*?</\1>", "", interieur, flags=re.S)


def svg_arche(dossier):
    """Piste B : la variante sans remparts vue par une fenêtre en arc, comme la porte de la ville."""
    x0, x1, haut, bas = 27.0, 119.0, 92.0, 190.0
    rayon = (x1 - x0) / 2
    arche = f"M{x0},{bas} V{haut + rayon} A{rayon},{rayon} 0 0 1 {x1},{haut + rayon} V{bas} Z"
    echelle = 0.72
    # Le rameau occupe x 18 à 146 et y 88 à 160 dans l'original : on le cadre dans la fenêtre.
    dx, dy = x0 - 12 * echelle, haut - 62 * echelle
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="146mm" height="216mm" viewBox="0 0 146 216">'
           f'<defs><clipPath id="arche"><path d="{arche}"/></clipPath></defs>'
           f'<g clip-path="url(#arche)"><g transform="translate({dx:.3f},{dy:.3f}) scale({echelle})">'
           f'{contenu_svg(IMAGES / "couverture-amandier-sans-remparts.svg")}</g></g>'
           f'<path d="{arche}" fill="none" stroke="#1E2B47" stroke-width="0.5"/>'
           f'<path d="M{x0 - 2.2},{bas + 2.2} V{haut + rayon} A{rayon + 2.2},{rayon + 2.2} 0 0 1 {x1 + 2.2},'
           f'{haut + rayon} V{bas + 2.2} Z" fill="none" stroke="#B4475C" stroke-width="0.35"/></svg>')
    cible = dossier / "piste-B-arche.svg"
    cible.write_text(svg, encoding="utf-8")
    return cible


def svg_paysage_arriere(dossier, dos):
    """Prolonge le ciel et les collines de Kouamé sur le dos et la quatrième, en miroir autour du dos."""
    largeur = FONDS_PERDUS + FORMAT_L + dos
    mauve, indigo = courbe(COLLINE_MAUVE), courbe(COLLINE_INDIGO)

    def bord(points):
        # Un point de la quatrième à u mm du pli correspond au point du plat 1 à 3 + u mm du bord du fichier.
        haut_au_pli = hauteur_a(points, FONDS_PERDUS)
        trace = [(largeur, haut_au_pli), (FONDS_PERDUS + FORMAT_L, haut_au_pli)]
        u = 0.0
        while u <= FONDS_PERDUS + FORMAT_L:
            trace.append((FONDS_PERDUS + FORMAT_L - u, hauteur_a(points, FONDS_PERDUS + u)))
            u += 0.5
        return " L".join(f"{x:.2f},{y:.2f}" for x, y in trace)

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{largeur}mm" height="216mm" '
           f'viewBox="0 0 {largeur} 216">'
           f'<rect x="0" y="0" width="{largeur}" height="104.3" fill="#1E2B47"/>'
           f'<rect x="0" y="104" width="{largeur}" height="24.3" fill="#5B5378"/>'
           f'<rect x="0" y="128" width="{largeur}" height="22.3" fill="#E59B5E"/>'
           f'<rect x="0" y="150" width="{largeur}" height="66" fill="#F3D9B1"/>'
           f'<path d="M{bord(mauve)} L-1,{hauteur_a(mauve, 146):.2f} L-1,200 L{largeur},200 Z" fill="#5B5378"/>'
           f'<path d="M{bord(indigo)} L-1,{hauteur_a(indigo, 146):.2f} L-1,216 L{largeur},216 Z" fill="#1E2B47"/>'
           f'</svg>')
    cible = dossier / "paysage-arriere.svg"
    cible.write_text(svg, encoding="utf-8")
    return cible, hauteur_a(mauve, FONDS_PERDUS), hauteur_a(indigo, FONDS_PERDUS)


# ---------- Piste C : « Arracher et planter » ----------

VERBES = [("ARRACHER", "nâthash"), ("ABATTRE", "nâthats"), ("RUINER", "ʼâbad"), ("DÉTRUIRE", "hâraç"),
          ("BÂTIR", "bânâh"), ("PLANTER", "nâṭaʻ")]   # Jérémie 1:10, mots hébreux vérifiés avec outils/hebreu.py
BARLOW = POLICES / "barlow-condensed"


def svg_frise(dossier, largeur, decalage=0.0):
    """Frise inspirée du bogolan, en pied de toute la couverture : zigzag crème et points sur fond rouille.
    decalage : abscisse du bord gauche dans le gabarit, pour que le motif se raccorde au pli du plat 1."""
    haut, bas = 206.0, 216.0
    pas, milieu, ampl = 6.0, 210.6, 1.4
    depart = -(decalage % pas)
    zigzag = " ".join(f"L{depart + k * pas / 2:.2f},{milieu + (ampl if k % 2 else -ampl):.2f}"
                      for k in range(int(largeur / pas * 2) + 5))
    points = "".join(f'<circle cx="{depart + k * pas + pas / 2:.2f}" cy="{milieu + 0.4:.2f}" r="0.42" fill="#EFE3C8"/>'
                     for k in range(int(largeur / pas) + 2))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{largeur}mm" height="216mm" viewBox="0 0 {largeur} 216">'
           f'<rect x="0" y="{haut}" width="{largeur}" height="{bas - haut}" fill="#9C4A33"/>'
           f'<rect x="0" y="{haut}" width="{largeur}" height="0.5" fill="#7A4031"/>'
           f'<rect x="0" y="{haut + 1.1}" width="{largeur}" height="0.35" fill="#EFE3C8"/>'
           f'<rect x="0" y="{bas - 2.3}" width="{largeur}" height="0.35" fill="#EFE3C8"/>'
           f'<path d="M{depart:.2f},{milieu - ampl} {zigzag}" fill="none" stroke="#EFE3C8" stroke-width="0.45" '
           f'stroke-linejoin="miter"/>{points}</svg>')
    cible = dossier / f"frise-{largeur:.1f}-{decalage:.1f}.svg"
    cible.write_text(svg, encoding="utf-8")
    return cible


def fleur(cx, cy, r, angle):
    """Fleur d'amandier : cinq pétales échancrés, cœur carmin, étamines or (charte/illustration.md)."""
    import math
    petales = []
    for k in range(5):
        a = math.radians(angle + k * 72)
        px, py = cx + r * 0.62 * math.cos(a), cy + r * 0.62 * math.sin(a)
        deg = math.degrees(a) + 90
        petales.append(f'<g transform="translate({px:.2f},{py:.2f}) rotate({deg:.1f})">'
                       f'<path d="M0,{r * 0.55:.2f} C{-r * 0.62:.2f},{r * 0.3:.2f} {-r * 0.6:.2f},{-r * 0.55:.2f} '
                       f'{-r * 0.16:.2f},{-r * 0.6:.2f} L0,{-r * 0.42:.2f} L{r * 0.16:.2f},{-r * 0.6:.2f} '
                       f'C{r * 0.6:.2f},{-r * 0.55:.2f} {r * 0.62:.2f},{r * 0.3:.2f} 0,{r * 0.55:.2f} Z" '
                       f'fill="#F7E9E3" stroke="#8A5A44" stroke-width="0.18"/></g>')
    etamines = "".join(f'<circle cx="{cx + r * 0.3 * math.cos(math.radians(a)):.2f}" '
                       f'cy="{cy + r * 0.3 * math.sin(math.radians(a)):.2f}" r="{r * 0.05:.2f}" fill="#E2B85C"/>'
                       for a in range(0, 360, 36))
    return "".join(petales) + f'<circle cx="{cx}" cy="{cy}" r="{r * 0.2:.2f}" fill="#B4475C"/>' + etamines


def bouton(cx, cy, angle):
    return (f'<g transform="translate({cx},{cy}) rotate({angle})">'
            f'<ellipse cx="0" cy="-0.9" rx="0.85" ry="1.35" fill="#B4475C"/>'
            f'<path d="M-0.8,0 Q0,0.9 0.8,0 L0.5,-0.5 L-0.5,-0.5 Z" fill="#8A5A44"/></g>')


def svg_branche_c(dossier, depart):
    """Branche d'amandier (Jérémie 1:11-12) qui pousse depuis « PLANTER » vers le coin haut droit.
    Tout reste au-dessus de 108 mm : l'amorce du titre commence à 124 mm (défaut de l'aperçu Figma corrigé)."""
    x0, y0 = depart
    tronc = f"M{x0},{y0} C{x0 + 22},{y0 - 4} {x0 + 36},{y0 - 26} {x0 + 48},{y0 - 44} S{x0 + 70},{y0 - 70} {x0 + 84},{y0 - 80}"
    rameaux = [f"M{x0 + 40},{y0 - 32} C{x0 + 50},{y0 - 30} {x0 + 58},{y0 - 24} {x0 + 66},{y0 - 21}",
               f"M{x0 + 56},{y0 - 58} C{x0 + 52},{y0 - 66} {x0 + 47},{y0 - 72} {x0 + 44},{y0 - 78}",
               f"M{x0 + 18},{y0 - 8} C{x0 + 24},{y0 - 2} {x0 + 28},{y0 + 2} {x0 + 33},{y0 + 4}"]
    traits = (f'<path d="{tronc}" fill="none" stroke="#8A5A44" stroke-width="1.5" stroke-linecap="round"/>'
              + "".join(f'<path d="{r}" fill="none" stroke="#8A5A44" stroke-width="0.8" stroke-linecap="round"/>'
                        for r in rameaux))
    fleurs = [(x0 + 13, y0 - 6, 4.2, 10), (x0 + 33, y0 + 3, 3.6, 40), (x0 + 30, y0 - 24, 4.8, -20),
              (x0 + 66, y0 - 21, 5.2, 15), (x0 + 47, y0 - 46, 4.4, 30), (x0 + 44, y0 - 79, 4.6, -10),
              (x0 + 66, y0 - 66, 5.0, 5), (x0 + 83, y0 - 80, 4.4, 20)]
    boutons = [(x0 + 6, y0 - 1, 70), (x0 + 24, y0 - 15, -30), (x0 + 55, y0 - 36, 40), (x0 + 58, y0 - 56, -50),
               (x0 + 76, y0 - 75, 30), (x0 + 52, y0 - 64, -20)]
    corps = traits + "".join(bouton(*b) for b in boutons) + "".join(fleur(*f) for f in fleurs)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="146mm" height="216mm" viewBox="0 0 146 216">{corps}</svg>')
    cible = dossier / "branche-c.svg"
    cible.write_text(svg, encoding="utf-8")
    return cible


CSS_C = """
.c-auteur { font-family: "Barlow Condensed"; font-weight: 600; font-size: 9.5pt; letter-spacing: 0.3em; line-height: 1; }
.c-pastille { position: absolute; font-family: "Barlow Condensed"; font-weight: 600; font-size: 7.5pt; letter-spacing: 0.14em;
              line-height: 1; border: 0.6pt solid; border-radius: 3mm; box-sizing: border-box; text-align: center; }
.c-verbe { position: absolute; font-family: "Barlow Condensed"; line-height: 1; white-space: nowrap; }
.c-hebreu { position: absolute; font-family: "Fraunces"; font-style: italic; font-size: 7pt; line-height: 1; white-space: nowrap; }
.c-barre { position: absolute; height: 0; border-top: 1.1pt solid; }
.c-amorce { font-family: "Fraunces"; font-style: italic; font-size: 13.5pt; line-height: 1; white-space: nowrap; }
.c-nom { font-family: "Barlow Condensed"; font-weight: 900; line-height: 1; white-space: nowrap; }
.c-genre { font-family: "Barlow Condensed"; font-weight: 600; font-size: 9.5pt; letter-spacing: 0.3em; line-height: 1; }
.c-editeur { font-family: "Barlow Condensed"; font-weight: 500; font-size: 8pt; letter-spacing: 0.32em; line-height: 1; }
.c-vers { font-family: "Fraunces"; font-style: italic; font-size: 13pt; line-height: 16.5pt; }
.c-ref { font-family: "Barlow Condensed"; font-weight: 600; font-size: 8pt; letter-spacing: 0.24em; line-height: 1; }
.c-presentation p { font-family: "EB Garamond Livre"; font-size: 10.5pt; line-height: 13.8pt; margin: 0;
                    text-align: justify; hyphens: manual; text-indent: 0; }
.c-presentation p + p { margin-top: 3.2mm; }
.c-presentation .lettrine { float: left; font-family: "Fraunces"; font-weight: 600; font-size: 36pt; line-height: 30pt;
                            margin: 1.2pt 1.6mm 0 0; }
.c-presentation p.envoi { font-style: italic; text-align: left; }
.c-filet { position: absolute; height: 0; border-top: 0.6pt solid; }
.c-bio-titre { font-family: "Barlow Condensed"; font-weight: 600; font-size: 8pt; letter-spacing: 0.3em; line-height: 1; }
.c-bio { font-family: "EB Garamond Livre"; font-size: 9.5pt; line-height: 12.4pt; text-align: justify; hyphens: manual; }
.c-mention { font-family: "Barlow Condensed"; font-weight: 500; font-size: 7.5pt; letter-spacing: 0.06em; line-height: 10pt; }
"""


def largeur_police_mm(texte, famille_fichier, corps_pt, interlettrage_em=0.0):
    return largeur_texte_mm(texte, famille_fichier, corps_pt, interlettrage_em)


def plat1_c(x0, impression, livre, dossier, decalage_frise=0.0):
    c = {nom: couleur(nom, impression) for nom in ("encre", "creme", "or", "ardoise")}
    elements = [f'<div class="bloc" style="left:{x0}mm; top:0; width:146mm; height:216mm; background:{c["encre"]}"></div>']
    gauche, utile = x0 + 8, 130
    elements.append(f'<div class="bloc centre c-auteur" style="left:{gauche}mm; top:15mm; width:{utile}mm; '
                    f'color:{c["creme"]}">{echapper(livre["auteur"]).upper()}</div>')
    elements.append(f'<div class="c-pastille" style="left:{x0 + 14}mm; top:25.5mm; width:25mm; height:5.4mm; '
                    f'padding-top:1.45mm; color:{c["or"]}; border-color:{c["or"]}">JÉRÉMIE 1:10</div>')
    # Les six verbes de Jérémie 1:10 : quatre barrés en ardoise, « bâtir » et « planter » en or.
    haut, x_verbe, depart_branche = 35.0, x0 + 14, None
    for rang, (verbe, hebreu) in enumerate(VERBES):
        construit = rang >= 4
        corps, graisse = (33, 700) if construit else (24, 600)
        fichier = BARLOW / f"barlow-condensed-latin-{graisse}-normal.woff2"
        largeur = largeur_texte_mm(verbe, fichier, corps)
        teinte = c["or"] if construit else c["ardoise"]
        hauteur_ligne = corps / MM
        elements.append(f'<div class="c-verbe" style="left:{x_verbe}mm; top:{haut:.2f}mm; font-size:{corps}pt; '
                        f'font-weight:{graisse}; color:{teinte}">{verbe}</div>')
        if not construit:
            elements.append(f'<div class="c-barre" style="left:{x_verbe - 0.6:.2f}mm; top:{haut + hauteur_ligne * 0.47:.2f}mm; '
                            f'width:{largeur + 1.2:.2f}mm; border-top-color:{c["ardoise"]}"></div>')
        elements.append(f'<div class="c-hebreu" style="left:{x_verbe + largeur + 2.2:.2f}mm; '
                        f'top:{haut + hauteur_ligne * 0.62:.2f}mm; color:{teinte}">{hebreu}</div>')
        if verbe == "PLANTER":
            depart_branche = (14 + largeur + 13.5, haut + hauteur_ligne * 0.5)
        haut += hauteur_ligne + (4.2 if rang == 3 else 1.6)
    branche = svg_branche_c(dossier, depart_branche)
    elements.append(f'<img class="bloc" src="{branche.as_uri()}" style="left:{x0}mm; top:0; width:146mm; height:216mm">')
    # Titre : amorce en Fraunces italique, nom en Barlow Condensed Black sur toute la largeur utile.
    mots = livre["titre"].split()
    amorce, nom = " ".join(mots[:-1]), mots[-1].upper()
    elements.append(f'<div class="bloc centre c-amorce" style="left:{gauche}mm; top:124mm; width:{utile}mm; '
                    f'color:{c["creme"]}">{echapper(amorce)}</div>')
    noir = BARLOW / "barlow-condensed-latin-900-normal.woff2"
    corps_nom = 100 * 124 / largeur_texte_mm(nom, noir, 100)
    elements.append(f'<div class="bloc centre c-nom" style="left:{gauche}mm; top:131mm; width:{utile}mm; '
                    f'font-size:{corps_nom:.1f}pt; color:{c["creme"]}">{echapper(nom)}</div>')
    elements.append(f'<div class="bloc centre c-genre" style="left:{gauche}mm; top:{131 + corps_nom / MM * 0.98:.2f}mm; '
                    f'width:{utile}mm; color:{c["or"]}">{echapper(livre["sous_titre"]).upper()}</div>')
    elements.append(f'<div class="bloc centre c-editeur" style="left:{gauche}mm; top:196mm; width:{utile}mm; '
                    f'color:{c["creme"]}">{echapper(livre["editeur"]["nom"]).upper()}</div>')
    frise = svg_frise(dossier, 146, decalage_frise)
    elements.append(f'<img class="bloc" src="{frise.as_uri()}" style="left:{x0}mm; top:0; width:146mm; height:216mm">')
    return elements


def plat4_et_dos_c(dos, impression, livre, quatrieme, dossier):
    c = {nom: couleur(nom, impression) for nom in ("encre", "creme", "or", "ardoise")}
    noir, blanc = couleur("noir", impression), couleur("blanc", impression)
    largeur_arriere = FONDS_PERDUS + FORMAT_L + dos
    elements = [f'<div class="bloc" style="left:0; top:0; width:{largeur_arriere}mm; height:216mm; background:{c["encre"]}"></div>']
    gauche, largeur = FONDS_PERDUS + 12, FORMAT_L - 24
    vers = "<br>".join(echapper(insecables(v)) for v in quatrieme["vers"])
    reference = insecables(quatrieme["reference"]).strip("()").upper()
    elements.append(f'<div class="bloc" style="left:{gauche}mm; top:14mm; width:{largeur}mm">'
                    f'<div class="c-vers" style="color:{c["creme"]}">{vers}</div>'
                    f'<div class="c-ref" style="margin-top:3mm; color:{c["or"]}">{echapper(reference)}</div></div>')
    paragraphes = quatrieme["paragraphes"]
    premier = echapper(insecables(paragraphes[0]))
    corps = (f'<p><span class="lettrine" style="color:{c["or"]}">{premier[0]}</span>{premier[1:]}</p>'
             + "".join(f"<p>{echapper(insecables(p))}</p>" for p in paragraphes[1:-1])
             + f'<p class="envoi" style="color:{c["or"]}">{echapper(insecables(paragraphes[-1]))}</p>')
    elements.append(f'<div class="bloc c-presentation" lang="fr" style="left:{gauche}mm; top:40mm; '
                    f'width:{largeur}mm; color:{c["creme"]}">{corps}</div>')
    bio = " ".join(ligne.strip() for ligne in livre["biographie_auteur"].strip().splitlines())
    elements.append(f'<div class="c-filet" style="left:{gauche}mm; top:131mm; width:18mm; border-top-color:{c["or"]}"></div>')
    elements.append(f'<div class="bloc" style="left:{gauche}mm; top:135mm; width:{largeur}mm">'
                    f'<div class="c-bio-titre" style="color:{c["or"]}">L’AUTEUR</div>'
                    f'<div class="c-bio" style="margin-top:2.4mm; color:{c["creme"]}">{echapper(insecables(bio))}</div></div>')
    mentions = quatrieme["mentions"]
    ean_l, ean_h = EAN_L * EAN_GRANDISSEMENT, EAN_H * EAN_GRANDISSEMENT
    cart_l, cart_h = ean_l + 3, ean_h + 3
    cart_x = FONDS_PERDUS + FORMAT_L - 12 - cart_l
    bas_utile = 203.0   # au-dessus de la frise (206 mm), et à plus de 5 mm de la coupe
    cart_y = bas_utile - cart_h
    elements.append(f'<div class="cartouche" style="left:{cart_x:.2f}mm; top:{cart_y:.2f}mm; width:{cart_l:.2f}mm; '
                    f'height:{cart_h:.2f}mm; background:{blanc}">'
                    f'<div class="cadre" style="left:1.5mm; top:1.5mm; width:{ean_l:.2f}mm; height:{ean_h:.2f}mm; '
                    f'border-color:{noir}"></div>'
                    f'<div class="isbn" style="top:{cart_h / 2 - 3.2:.2f}mm; color:{noir}">{echapper(mentions["ISBN"])}</div>'
                    f'<div class="isbn" style="top:{cart_h / 2 + 0.8:.2f}mm; font-size:6pt; color:{noir}">'
                    f'EAN-13 à {EAN_GRANDISSEMENT * 100:.0f}&nbsp;%</div></div>')
    elements.append(f'<div class="bloc c-mention" style="left:{gauche}mm; top:{bas_utile - 21:.2f}mm; '
                    f'width:{cart_x - gauche - 6:.2f}mm; color:{c["creme"]}">'
                    f'<i style="font-family:Fraunces">{echapper(insecables(mentions["Version biblique"]))}</i><br><br>'
                    f'<span style="color:{c["or"]}; font-weight:600; letter-spacing:0.24em">'
                    f'{echapper(mentions["Éditeur"].split(",")[0]).upper()}</span>'
                    f'{echapper(insecables(" ·" + mentions["Éditeur"].split(",", 1)[1]))}<br>'
                    f'{echapper(insecables("Prix : " + mentions["Prix"]))}</div>')
    # Dos, lu de bas en haut : amorce en Fraunces italique et nom en Barlow Black, auteur en or plus bas.
    if dos >= DOS_MIN_TEXTE:
        x_dos = FONDS_PERDUS + FORMAT_L
        mots = livre["titre"].split()
        amorce, nom = " ".join(mots[:-1]), mots[-1].upper()
        corps_dos = min(10.5, (dos - 2 * SECURITE_DOS) / 0.3528 * 0.9)
        fraunces = POLICES / "fraunces" / "fraunces-latin-400-italic.woff2"
        long_titre = (largeur_texte_mm(nom, BARLOW / "barlow-condensed-latin-900-normal.woff2", corps_dos + 2)
                      + 3 + largeur_texte_mm(amorce, fraunces, corps_dos * 0.72))
        bas_titre, haut_titre = 150.0, FONDS_PERDUS + SECURITE + 8
        if long_titre > bas_titre - haut_titre:
            sys.exit(f"Le titre du dos ne tient pas : {long_titre:.1f} mm pour {bas_titre - haut_titre:.1f} mm.")
        zones = [(f'<span class="c-nom" style="font-size:{corps_dos + 2:.2f}pt">{echapper(nom)}</span>&#8195;'
                  f'<span class="c-amorce" style="font-size:{corps_dos * 0.72:.2f}pt">{echapper(amorce)}</span>',
                  c["creme"], haut_titre, bas_titre),
                 (f'<span class="c-editeur" style="font-size:7pt; letter-spacing:0.28em; font-weight:600">'
                  f'{echapper(livre["auteur"]).upper()}</span>', c["or"], 156.0, 201.0)]
        for contenu, teinte, haut, bas in zones:
            longueur = bas - haut
            centre_x, centre_y = x_dos + dos / 2, (haut + bas) / 2
            elements.append(f'<div class="dos" style="left:{centre_x - longueur / 2:.3f}mm; top:{centre_y - dos / 2:.3f}mm; '
                            f'width:{longueur:.3f}mm; height:{dos:.3f}mm; line-height:{dos:.3f}mm; color:{teinte}; '
                            f'text-align:{"left" if haut < 100 else "right"}">{contenu}</div>')
    frise = svg_frise(dossier, largeur_arriere)
    elements.append(f'<img class="bloc" src="{frise.as_uri()}" style="left:0; top:0; width:{largeur_arriere}mm; height:216mm">')
    return elements


# ---------- Mise en page ----------

CSS_COMMUN = """
@page { margin: 0; }
html, body { margin: 0; padding: 0; }
body { position: relative; font-family: "Alegreya Sans"; hyphens: none; }
.bloc { position: absolute; }
.centre { text-align: center; }
.auteur { font-weight: 500; font-size: 10.5pt; letter-spacing: 0.2em; line-height: 1; }
.titre-haut { font-weight: 500; font-size: 18.5pt; line-height: 1.12; }
.titre-nom { font-weight: 800; font-size: 66pt; line-height: 1; letter-spacing: 0.005em; }
.genre { font-weight: 700; font-size: 9.5pt; letter-spacing: 0.32em; line-height: 1; }
.filet { position: absolute; height: 0; border-top-style: solid; border-top-width: 0.7pt; }
.editeur { font-weight: 500; font-size: 7.5pt; letter-spacing: 0.24em; line-height: 1; }
.vers { font-family: "EB Garamond Livre"; font-style: italic; font-size: 13.5pt; line-height: 1.3; }
.reference { font-size: 8.5pt; line-height: 1; margin-top: 2mm; }
.presentation p { font-family: "EB Garamond Livre"; font-size: 10.5pt; line-height: 13.6pt; margin: 0;
                  text-align: justify; hyphens: manual; text-indent: 1.2em; }
.presentation p:first-child { text-indent: 0; }
.presentation p.envoi { text-indent: 0; margin-top: 2.2mm; font-style: italic; text-align: left; }
.bio-titre { font-family: "Alegreya Sans"; font-weight: 700; font-size: 7.5pt; letter-spacing: 0.24em; }
.bio { font-family: "EB Garamond Livre"; font-size: 9.5pt; line-height: 12pt; text-align: justify; hyphens: manual; }
.mention { font-size: 7.5pt; line-height: 10pt; }
.cartouche { position: absolute; }
.cartouche .cadre { position: absolute; border: 0.4pt dashed; box-sizing: border-box; }
.cartouche .isbn { position: absolute; left: 0; right: 0; text-align: center; font-size: 8pt; line-height: 1; }
.dos { position: absolute; transform-origin: center center; transform: rotate(-90deg);
       white-space: nowrap; overflow: hidden; }
"""


def plat1(piste, x0, impression, livre, illustration):
    """Éléments du plat 1 ; x0 est l'abscisse du bord gauche du fichier du plat (fonds perdus compris)."""
    theme = THEMES[piste]
    c = {cle: couleur(nom, impression) for cle, nom in theme.items()}
    mots = livre["titre"].split()
    haut1, haut2 = couper_titre(mots[:-1])
    nom = mots[-1]
    centre_l = 130  # bloc utile de 8 à 138 mm (sécurité de 5 mm depuis la coupe)
    elements = []
    if piste == "A":
        elements.append(f'<img class="bloc" src="{illustration.as_uri()}" '
                        f'style="left:{x0}mm; top:0; width:146mm; height:216mm">')
        haut_auteur, haut_titre, haut_nom, haut_genre, haut_editeur = 15.0, 26.0, 40.5, 74.5, 199.0
    else:
        elements.append(f'<div class="bloc" style="left:{x0}mm; top:0; width:146mm; height:216mm; '
                        f'background:{c["fond"]}"></div>')
        elements.append(f'<img class="bloc" src="{illustration.as_uri()}" '
                        f'style="left:{x0}mm; top:0; width:146mm; height:216mm">')
        haut_auteur, haut_titre, haut_nom, haut_genre, haut_editeur = 14.0, 24.5, 39.0, 73.0, 199.0
    gauche = x0 + 8
    elements.append(f'<div class="bloc centre auteur" style="left:{gauche}mm; top:{haut_auteur}mm; '
                    f'width:{centre_l}mm; color:{c["titre"]}">{echapper(livre["auteur"]).upper()}</div>')
    elements.append(f'<div class="bloc centre titre-haut" style="left:{gauche}mm; top:{haut_titre}mm; '
                    f'width:{centre_l}mm; color:{c["titre"]}">{echapper(haut1)}<br>{echapper(haut2)}</div>')
    elements.append(f'<div class="bloc centre titre-nom" style="left:{gauche}mm; top:{haut_nom}mm; '
                    f'width:{centre_l}mm; color:{c["titre"]}">{echapper(nom)}</div>')
    genre = livre["sous_titre"].upper()
    largeur_genre = largeur_texte_mm(genre, POLICES / "alegreya-sans" / "alegreya-sans-latin-700-normal.woff2",
                                     9.5, 0.32)
    milieu = x0 + 73
    for sens in (-1, 1):
        debut = milieu + sens * (largeur_genre / 2 + 4)
        fin = milieu + sens * (largeur_genre / 2 + 4 + 14)
        elements.append(f'<div class="filet" style="left:{min(debut, fin):.2f}mm; top:{haut_genre + 1.55:.2f}mm; '
                        f'width:14mm; border-top-color:{c["accent"]}"></div>')
    couleur_genre = c["accent"] if piste == "B" else c["titre"]
    elements.append(f'<div class="bloc centre genre" style="left:{gauche}mm; top:{haut_genre}mm; '
                    f'width:{centre_l}mm; color:{couleur_genre}">{echapper(genre)}</div>')
    elements.append(f'<div class="bloc centre editeur" style="left:{gauche}mm; top:{haut_editeur}mm; '
                    f'width:{centre_l}mm; color:{c["discret"]}">{echapper(livre["editeur"]["nom"]).upper()}</div>')
    return elements


def plat4_et_dos(piste, dos, impression, livre, quatrieme, paysage):
    theme = THEMES[piste]
    c = {cle: couleur(nom, impression) for cle, nom in theme.items()}
    noir, blanc = couleur("noir", impression), couleur("blanc", impression)
    elements = []
    largeur_arriere = FONDS_PERDUS + FORMAT_L + dos
    if piste == "A":
        fichier, _, haut_indigo_dos = paysage
        elements.append(f'<img class="bloc" src="{fichier.as_uri()}" '
                        f'style="left:0; top:0; width:{largeur_arriere}mm; height:216mm">')
    else:
        haut_indigo_dos = None
        elements.append(f'<div class="bloc" style="left:0; top:0; width:{largeur_arriere}mm; height:216mm; '
                        f'background:{c["fond"]}"></div>')

    # Plat 4 : coupe de 3 à 143 mm, texte à 12 mm de la coupe (sécurité 5 mm, marge de lecture en plus).
    gauche, largeur = FONDS_PERDUS + 12, FORMAT_L - 24
    vers = "<br>".join(echapper(insecables(v)) for v in quatrieme["vers"])
    elements.append(f'<div class="bloc" style="left:{gauche}mm; top:14mm; width:{largeur}mm; color:{c["titre"]}">'
                    f'<div class="vers">{vers}</div>'
                    f'<div class="reference" style="color:{c["titre"]}">{echapper(insecables(quatrieme["reference"]))}'
                    f'</div></div>')
    paragraphes = quatrieme["paragraphes"]
    corps = "".join(f"<p>{echapper(insecables(p))}</p>" for p in paragraphes[:-1])
    corps += f'<p class="envoi">{echapper(insecables(paragraphes[-1]))}</p>'
    elements.append(f'<div class="bloc presentation" lang="fr" style="left:{gauche}mm; top:33mm; '
                    f'width:{largeur}mm; color:{c["texte"]}">{corps}</div>')

    # Version biblique sous la présentation, sur l'indigo du ciel.
    mentions = quatrieme["mentions"]
    elements.append(f'<div class="bloc mention" style="left:{gauche}mm; top:92mm; width:{largeur}mm; '
                    f'color:{c["texte"]}; font-style:italic">{echapper(insecables(mentions["Version biblique"]))}</div>')

    # Biographie dans la bande mauve (104 à 128 mm sur toute la largeur) : amande sur mauve, contraste 6 : 1.
    bio = " ".join(ligne.strip() for ligne in livre["biographie_auteur"].strip().splitlines())
    elements.append(f'<div class="bloc bio" style="left:{gauche}mm; top:108mm; width:{largeur}mm; '
                    f'color:{c["texte"]}"><span class="bio-titre" style="color:{c["titre"]}">L’AUTEUR</span>'
                    f'&#8195;{echapper(insecables(bio))}</div>')

    # Bas du plat 4, sur l'indigo des collines : éditeur et prix à gauche, cartouche du code-barres à droite.
    ean_l, ean_h = EAN_L * EAN_GRANDISSEMENT, EAN_H * EAN_GRANDISSEMENT
    cart_l, cart_h = ean_l + 3, ean_h + 3
    cart_x = FONDS_PERDUS + FORMAT_L - 12 - cart_l
    bas_utile = FONDS_PERDUS + FORMAT_H - SECURITE - 1
    cart_y = bas_utile - cart_h
    elements.append(f'<div class="cartouche" style="left:{cart_x:.2f}mm; top:{cart_y:.2f}mm; width:{cart_l:.2f}mm; '
                    f'height:{cart_h:.2f}mm; background:{blanc}">'
                    f'<div class="cadre" style="left:1.5mm; top:1.5mm; width:{ean_l:.2f}mm; height:{ean_h:.2f}mm; '
                    f'border-color:{noir}"></div>'
                    f'<div class="isbn" style="top:{cart_h / 2 - 3.2:.2f}mm; color:{noir}">'
                    f'{echapper(mentions["ISBN"])}</div>'
                    f'<div class="isbn" style="top:{cart_h / 2 + 0.8:.2f}mm; font-size:6pt; color:{noir}">'
                    f'EAN-13 à {EAN_GRANDISSEMENT * 100:.0f}&nbsp;%</div></div>')
    elements.append(f'<div class="bloc mention" style="left:{gauche}mm; top:{bas_utile - 8.5:.2f}mm; '
                    f'width:{cart_x - gauche - 6:.2f}mm; color:{c["texte"]}">'
                    f'<span style="color:{c["titre"]}; font-weight:700; letter-spacing:0.18em; margin-right:-0.18em">'
                    f'{echapper(mentions["Éditeur"].split(",")[0]).upper()}</span>'
                    f'{echapper(insecables("," + mentions["Éditeur"].split(",", 1)[1]))}<br>'
                    f'{echapper(insecables("Prix : " + mentions["Prix"]))}</div>')

    # Dos, lu de bas en haut. Piste A : titre sur l'indigo du ciel, auteur sur l'indigo des collines.
    if dos >= DOS_MIN_TEXTE:
        x_dos = FONDS_PERDUS + FORMAT_L
        corps_dos = min(9.0, (dos - 2 * SECURITE_DOS) / 0.3528 * 0.62)
        police_titre = POLICES / "alegreya-sans" / "alegreya-sans-latin-700-normal.woff2"
        police_auteur = POLICES / "alegreya-sans" / "alegreya-sans-latin-500-normal.woff2"
        if piste == "A":
            zones = [(livre["titre"], police_titre, 700, c["titre"], 104 - 4, FONDS_PERDUS + SECURITE + 2),
                     (livre["auteur"], police_auteur, 500, c["titre"], 216 - FONDS_PERDUS - SECURITE - 1,
                      haut_indigo_dos + 3)]
        else:
            zones = [(livre["titre"], police_titre, 700, c["titre"], 120, FONDS_PERDUS + SECURITE + 2),
                     (livre["auteur"], police_auteur, 500, c["titre"], 216 - FONDS_PERDUS - SECURITE - 1, 140)]
        for texte, police, graisse, teinte, bas, haut in zones:
            longueur_dispo = bas - haut
            corps = corps_dos
            while largeur_texte_mm(texte, police, corps) > longueur_dispo and corps > 6:
                corps -= 0.25
            if largeur_texte_mm(texte, police, corps) > longueur_dispo:
                sys.exit(f"Le texte du dos « {texte} » ne tient pas en {longueur_dispo:.1f} mm.")
            centre_x, centre_y = x_dos + dos / 2, (haut + bas) / 2
            elements.append(f'<div class="dos centre" style="left:{centre_x - longueur_dispo / 2:.3f}mm; '
                            f'top:{centre_y - dos / 2:.3f}mm; width:{longueur_dispo:.3f}mm; height:{dos:.3f}mm; '
                            f'line-height:{dos:.3f}mm; font-weight:{graisse}; font-size:{corps:.2f}pt; '
                            f'color:{teinte}">{echapper(texte)}</div>')
    return elements


def document(largeur, elements, polices):
    return (f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>{polices}\n{CSS_COMMUN}\n{CSS_C}\n'
            f'@page {{ size: {largeur:.3f}mm 216mm; }}\nbody {{ width: {largeur:.3f}mm; height: 216mm; }}'
            f'</style></head><body>{"".join(elements)}</body></html>')


# ---------- PDF ----------

def rvb_vers_cmjn(fichier_pdf):
    """Repasse en CMJN les couleurs RVB des SVG, d'après la palette ; refuse toute couleur hors palette."""
    table = {}
    for hexa, cmjn in PALETTE.values():
        cle = tuple(int(hexa[i:i + 2], 16) for i in (1, 3, 5))
        table[cle] = [v / 100 for v in cmjn]
    hors_palette = set()

    def convertir(flux):
        instructions = []
        for operandes, operateur in pikepdf.parse_content_stream(flux):
            op = str(operateur)
            if op in ("rg", "RG"):
                cle = tuple(round(float(v) * 255) for v in operandes)
                if cle not in table:
                    hors_palette.add("#%02X%02X%02X" % cle)
                else:
                    operandes = [pikepdf.Object.parse(f"{v:g}".encode()) for v in table[cle]]
                    operateur = pikepdf.Operator("k" if op == "rg" else "K")
            instructions.append((operandes, operateur))
        flux.write(pikepdf.unparse_content_stream(instructions))

    def formulaires(ressources, deja_vus):
        if ressources is None:
            return
        for objet in ressources.get("/XObject", {}).values():
            if objet.get("/Subtype") == "/Form" and objet.objgen not in deja_vus:
                deja_vus.add(objet.objgen)
                convertir(objet)
                formulaires(objet.get("/Resources"), deja_vus)

    with pikepdf.open(fichier_pdf, allow_overwriting_input=True) as pdf:
        for page in pdf.pages:
            page.contents_coalesce()
            convertir(page.obj.Contents)
            formulaires(page.obj.get("/Resources"), set())
        pdf.save(fichier_pdf)
    if hors_palette:
        sys.exit(f"Couleurs hors palette dans {fichier_pdf.name} : {', '.join(sorted(hors_palette))}")


def poser_boites(fichier_pdf, largeur_coupe):
    with pikepdf.open(fichier_pdf, allow_overwriting_input=True) as pdf:
        page = pdf.pages[0].obj
        largeur, hauteur = float(page.MediaBox[2]), float(page.MediaBox[3])
        page.BleedBox = pikepdf.Array([0, 0, largeur, hauteur])
        fp = FONDS_PERDUS * MM
        page.TrimBox = pikepdf.Array([fp, fp, fp + largeur_coupe * MM, hauteur - fp])
        pdf.save(fichier_pdf)


def composer(html, cible, configuration, impression, largeur_coupe):
    HTML(string=html, base_url=str(EDITION) + "/").write_pdf(cible, font_config=configuration)
    if impression:
        rvb_vers_cmjn(cible)
    poser_boites(cible, largeur_coupe)


def rendre_png(pdf, cible, ppp):
    subprocess.run(["pdftoppm", "-r", str(ppp), "-png", "-singlefile", str(pdf), str(cible.with_suffix(""))],
                   check=True)
    return Image.open(cible)


def rogner_a_la_coupe(image, largeur_mm, hauteur_mm):
    fx, fy = image.width / largeur_mm, image.height / hauteur_mm
    return image.crop((round(FONDS_PERDUS * fx), round(FONDS_PERDUS * fy),
                       round((largeur_mm - FONDS_PERDUS) * fx), round((hauteur_mm - FONDS_PERDUS) * fy)))


def reperes(image, largeur_mm, dos):
    """Aperçu de contrôle : coupe (rouge), plis du dos (cyan), zone de sécurité (vert)."""
    trace = ImageDraw.Draw(image)
    f = image.width / largeur_mm

    def rect(x0, y0, x1, y1, teinte):
        trace.rectangle([x0 * f, y0 * f, x1 * f, y1 * f], outline=teinte, width=2)

    fp = FONDS_PERDUS
    rect(fp, fp, largeur_mm - fp, 216 - fp, (220, 0, 0))
    for x in (fp + FORMAT_L, fp + FORMAT_L + dos):
        trace.line([x * f, 0, x * f, image.height], fill=(0, 200, 220), width=2)
    rect(fp + SECURITE, fp + SECURITE, fp + FORMAT_L - SECURITE, 216 - fp - SECURITE, (0, 170, 0))
    rect(fp + FORMAT_L + dos + SECURITE, fp + SECURITE, largeur_mm - fp - SECURITE, 216 - fp - SECURITE, (0, 170, 0))
    if dos >= DOS_MIN_TEXTE:
        rect(fp + FORMAT_L + SECURITE_DOS, fp + SECURITE, fp + FORMAT_L + dos - SECURITE_DOS, 216 - fp - SECURITE,
             (0, 170, 0))
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pages", type=int, default=160, help="nombre de pages de l'intérieur")
    parser.add_argument("--grammage", type=float, default=90, help="grammage du papier intérieur (g/m²)")
    parser.add_argument("--main", type=float, default=1.25, help="main du papier (cm³/g)")
    parser.add_argument("--dos", type=float, help="épaisseur du dos donnée par l'imprimeur (mm), prime sur le calcul")
    parser.add_argument("--piste", choices=["A", "B", "C"], default="C",
                        help="piste du gabarit complet et de l'EPUB (C retenue le 14 novembre 2026)")
    args = parser.parse_args()

    if args.pages % 2:
        sys.exit("Le nombre de pages doit être pair.")
    dos = args.dos if args.dos is not None else args.pages / 2 * args.grammage * args.main / 1000
    largeur_totale = 2 * FORMAT_L + dos + 2 * FONDS_PERDUS
    livre = yaml.safe_load((EDITION / "livre.yaml").read_text(encoding="utf-8"))
    quatrieme = lire_quatrieme()
    print(f"Dos : {dos:.2f} mm ({'imprimeur' if args.dos is not None else f'{args.pages} p. ÷ 2 × {args.grammage:g} g × {args.main:g} ÷ 1 000'})"
          f" ; largeur totale avec fonds perdus : {largeur_totale:.2f} mm"
          + ("" if dos >= DOS_MIN_TEXTE else " ; dos de moins de 6 mm : aucun texte au dos"))

    with tempfile.TemporaryDirectory() as dossier:
        travail = Path(dossier)
        configuration = FontConfiguration()
        polices = polices_corrigees(travail, FAMILLES_COUVERTURE)
        illustrations = {"A": IMAGES / "couverture-amandier.svg", "B": svg_arche(travail)}

        def plat_seul(piste, impression, decalage_frise=0.0):
            if piste == "C":
                return plat1_c(0, impression, livre, travail, decalage_frise)
            return plat1(piste, 0, impression, livre, illustrations[piste])

        # Les pistes A et B (abandonnées) ne sont régénérées que si on les demande.
        for piste in (("A", "B") if args.piste != "C" else ("C",)):
            for impression in (True, False):
                html = document(146, plat_seul(piste, impression), polices)
                cible = COUVERTURE / f"piste-{piste}.pdf" if impression else travail / f"piste-{piste}-rvb.pdf"
                composer(html, cible, configuration, impression, FORMAT_L)
            apercu = rendre_png(travail / f"piste-{piste}-rvb.pdf", travail / f"piste-{piste}.png", 150)
            apercu.save(COUVERTURE / f"piste-{piste}.png")
            coupe = rogner_a_la_coupe(apercu.convert("RGB"), 146, 216)
            vignette = coupe.resize((200, round(200 * FORMAT_H / FORMAT_L)), Image.LANCZOS)
            vignette.save(COUVERTURE / f"piste-{piste}-vignette-200.png")

        paysage = svg_paysage_arriere(travail, dos)
        x_plat1 = FONDS_PERDUS + FORMAT_L + dos - FONDS_PERDUS
        for impression in (True, False):
            # Le plat 1 est posé d'abord, ses 3 mm de fonds perdus glissés sous le dos ; le dos et la
            # quatrième le recouvrent jusqu'au pli, sans découpe au pli qui laisserait un filet clair.
            plat = plat_seul(args.piste, impression, x_plat1)
            fond = {"A": 1, "B": 2, "C": 1}[args.piste]
            elements = [f'<div class="bloc" style="left:{x_plat1:.3f}mm; top:0; width:146mm; height:216mm">'
                        f'{"".join(plat[:fond])}</div>']
            if args.piste == "C":
                elements += plat4_et_dos_c(dos, impression, livre, quatrieme, travail)
            else:
                elements += plat4_et_dos(args.piste, dos, impression, livre, quatrieme, paysage)
            elements.append(f'<div class="bloc" style="left:{x_plat1:.3f}mm; top:0; width:146mm; height:216mm">'
                            f'{"".join(plat[fond:])}</div>')
            html = document(largeur_totale, elements, polices)
            cible = COUVERTURE / "couverture-gabarit.pdf" if impression else travail / "gabarit-rvb.pdf"
            composer(html, cible, configuration, impression, 2 * FORMAT_L + dos)

        # Version RVB du gabarit, pour le livre complet à lire à l'écran (outils/livre_complet.py).
        (COUVERTURE / "couverture-gabarit-ecran.pdf").write_bytes((travail / "gabarit-rvb.pdf").read_bytes())
        apercu = rendre_png(travail / "gabarit-rvb.pdf", travail / "gabarit.png", 150).convert("RGB")
        apercu.save(COUVERTURE / "couverture-gabarit.png")
        reperes(apercu.copy(), largeur_totale, dos).save(COUVERTURE / "couverture-gabarit-reperes.png")

        # EPUB : plat 1 seul, à la coupe, 2 560 px de haut, RVB.
        grand = rendre_png(travail / f"piste-{args.piste}-rvb.pdf", travail / "epub.png", 600).convert("RGB")
        hauteur = 2560
        epub = rogner_a_la_coupe(grand, 146, 216).resize((round(hauteur * FORMAT_L / FORMAT_H), hauteur),
                                                         Image.LANCZOS)
        epub.save(COUVERTURE / "plat1-epub.jpg", quality=92, optimize=True, dpi=(300, 300))

    for nom in ((f"piste-{p}.pdf" for p in (("A", "B") if args.piste != "C" else ("C",)))):
        print(f"couverture/{nom}")
    for nom in ("couverture-gabarit.pdf", "couverture-gabarit-ecran.pdf", "plat1-epub.jpg"):
        print(f"couverture/{nom}")


if __name__ == "__main__":
    main()
