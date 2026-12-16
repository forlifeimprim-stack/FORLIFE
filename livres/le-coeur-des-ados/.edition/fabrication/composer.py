#!/usr/bin/env python3
"""Compose le PDF de lecture unique de « Le cœur des ados ».

Ordre : plat 1, intérieur (faux-titre, titre, mentions, sommaire, texte), plat 4.
Usage, depuis le dossier .edition : python3 fabrication/composer.py [--piste b|c]
Sans option, plats de la piste A ; avec --piste b ou c, plats de cette piste dans un PDF à part.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pikepdf
from bs4 import BeautifulSoup, NavigableString
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent
from weasyprint import CSS, HTML
from weasyprint.formatting_structure import boxes
from weasyprint.text.fonts import FontConfiguration

EDITION = Path(__file__).resolve().parent.parent
MANUSCRIT = EDITION / "manuscrit"
POLICES = EDITION / "fabrication" / "polices"
COUVERTURE = EDITION / "couverture"
CHARTE_CSS = EDITION / "charte" / "interieur.css"
SORTIE_PDF = EDITION / "sortie" / "le-coeur-des-ados-lecture.pdf"
SORTIE_PDF_PISTE_B = EDITION / "sortie" / "le-coeur-des-ados-lecture-piste-b.pdf"
SORTIE_PDF_PISTE_C = EDITION / "sortie" / "le-coeur-des-ados-lecture-piste-c.pdf"
# piste : (plat 1, plat 4, PDF produit), noms des sources HTML dans couverture/
PISTES = {
    "a": ("plat1", "plat4", SORTIE_PDF),
    "b": ("plat1-piste-b", "plat4-piste-b", SORTIE_PDF_PISTE_B),
    # piste C : composition de la piste B refaite avec des photos réelles (droits/images.md)
    "c": ("plat1-piste-c", "plat4-piste-b", SORTIE_PDF_PISTE_C),
}
INTERIEUR_PDF = EDITION / "fabrication" / "interieur.pdf"

TITRE = "Le cœur des ados"
SOUS_TITRE = "La voix des sans-voix"
AUTEUR = "Kouadio Koffi Elisée"

MENTIONS = [
    f"<em>{TITRE}</em>. {SOUS_TITRE}",
    AUTEUR,
    "© Kouadio Koffi Elisée, 2026. Tous droits réservés.",
    "Les citations bibliques sont tirées de la Bible Nouvelle Français courant, © Bibli'O.",
    "ISBN : en cours d'attribution",
    "Dépôt légal : en cours",
    "Composé à Bingerville, Côte d'Ivoire, 2026.",
]

# Fichiers fontsource retenus : (paquet npm, fichier woff, nom du TTF produit)
POLICES_SOURCES = [
    ("@fontsource/eb-garamond", "eb-garamond-latin-400-normal.woff", "garamond-400.ttf"),
    ("@fontsource/eb-garamond", "eb-garamond-latin-400-italic.woff", "garamond-400-italique.ttf"),
    ("@fontsource/eb-garamond", "eb-garamond-latin-600-normal.woff", "garamond-600.ttf"),
    ("@fontsource/eb-garamond", "eb-garamond-latin-600-italic.woff", "garamond-600-italique.ttf"),
    ("@fontsource/fraunces", "fraunces-latin-400-italic.woff", "fraunces-400-italique.ttf"),
    ("@fontsource/fraunces", "fraunces-latin-600-normal.woff", "fraunces-600.ttf"),
    ("@fontsource/fraunces", "fraunces-latin-600-italic.woff", "fraunces-600-italique.ttf"),
    ("@fontsource/fraunces", "fraunces-latin-800-normal.woff", "fraunces-800.ttf"),
    ("@fontsource/fraunces", "fraunces-latin-800-italic.woff", "fraunces-800-italique.ttf"),
]


# ---------------------------------------------------------------- polices

def completer_police(police: TTFont) -> None:
    """Ajoute l'espace fine insécable et l'astérisme, absents des sous-ensembles latin."""
    glyf, hmtx = police["glyf"], police["hmtx"]
    cmaps = [t for t in police["cmap"].tables if t.isUnicode()]
    cmap = police.getBestCmap()
    ordre = police.getGlyphOrder()

    def ajouter_glyphe(nom, glyphe, avance):
        ordre.append(nom)
        police.setGlyphOrder(ordre)
        glyf.glyphs[nom] = glyphe
        glyf.glyphOrder = ordre
        hmtx.metrics[nom] = (avance, 0)

    if 0x202F not in cmap:
        if 0x2009 in cmap:
            nom_fine = cmap[0x2009]
        else:
            nom_fine = "uni202F"
            ajouter_glyphe(nom_fine, Glyph(), police["head"].unitsPerEm // 6)
        for table in cmaps:
            table.cmap[0x202F] = nom_fine

    if 0x2042 not in cmap and 0x2A in cmap:
        etoile = cmap[0x2A]
        g = glyf[etoile]
        g.recalcBounds(glyf)
        echelle = 1.0
        largeur = (g.xMax - g.xMin) * echelle
        hauteur = (g.yMax - g.yMin) * echelle
        avance_etoile = hmtx[etoile][0]
        marge = avance_etoile * 0.12
        # deux étoiles en bas, une au-dessus, posées à partir de la ligne de base
        positions = [(marge, 0), (marge + largeur * 1.08, 0), (marge + largeur * 0.54, hauteur * 0.9)]
        asterisme = Glyph()
        asterisme.numberOfContours = -1
        asterisme.components = []
        for x, y in positions:
            c = GlyphComponent()
            c.glyphName = etoile
            c.x = round(x - g.xMin * echelle)
            c.y = round(y - g.yMin * echelle)
            c.flags = 0x4  # ROUND_XY_TO_GRID
            c.transform = [[echelle, 0], [0, echelle]]
            asterisme.components.append(c)
        ajouter_glyphe("uni2042", asterisme, round(marge * 2 + largeur * 2.08))
        glyf["uni2042"].recalcBounds(glyf)
        for table in cmaps:
            table.cmap[0x2042] = "uni2042"
    police["maxp"].numGlyphs = len(ordre)


def preparer_polices() -> None:
    manquants = [s for s in POLICES_SOURCES if not (POLICES / s[2]).exists()]
    if not manquants:
        return
    POLICES.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as dossier:
        dossier = Path(dossier)
        for paquet in sorted({s[0] for s in manquants}):
            sortie = subprocess.run(["npm", "pack", paquet, "--silent"], cwd=dossier,
                                    check=True, capture_output=True, text=True)
            archive = dossier / sortie.stdout.strip().splitlines()[-1]
            cible = dossier / paquet.split("/")[-1]
            cible.mkdir()
            subprocess.run(["tar", "xzf", str(archive), "-C", str(cible)], check=True)
        for paquet, woff, ttf in manquants:
            police = TTFont(dossier / paquet.split("/")[-1] / "package" / "files" / woff)
            police.flavor = None
            completer_police(police)
            police.save(POLICES / ttf)
    print(f"polices préparées dans {POLICES}")


def css_polices() -> str:
    familles = {"garamond": "Garamond Livre", "fraunces": "Fraunces Livre"}
    regles = []
    for _, _, ttf in POLICES_SOURCES:
        famille, graisse, *style = Path(ttf).stem.split("-")
        regles.append(
            "@font-face { font-family: '%s'; src: url('%s'); font-weight: %s; font-style: %s; }"
            % (familles[famille], (POLICES / ttf).as_uri(), graisse, "italic" if style else "normal"))
    return "\n".join(regles)


# ---------------------------------------------------------------- manuscrit

def fichiers_manuscrit() -> list[Path]:
    """Version corrigée de chaque fichier quand elle existe, dans l'ordre alphabétique."""
    choisis = []
    for original in sorted(MANUSCRIT.glob("*.md")):
        if original.stem.endswith("-corrige"):
            continue
        corrige = original.with_name(original.stem + "-corrige.md")
        choisis.append(corrige if corrige.exists() else original)
    return choisis


def markdown_vers_html(fichiers: list[Path]) -> str:
    texte = "\n\n".join(f.read_text(encoding="utf-8").strip() for f in fichiers) + "\n"
    sortie = subprocess.run(
        ["pandoc", "-f", "markdown+hard_line_breaks", "-t", "html5", "--section-divs", "--wrap=none"],
        input=texte, capture_output=True, text=True, check=True)
    return sortie.stdout


def espaces_insecables(soup: BeautifulSoup) -> None:
    """Empêche les ponctuations hautes et les guillemets de partir seuls en début de ligne.

    Ne change aucun caractère visible : seule la nature de l'espace change.
    """
    for noeud in list(soup.find_all(string=True)):
        texte = str(noeud)
        nouveau = re.sub(r" ([;!?»])", " \\1", texte)
        nouveau = re.sub(r" :", " :", nouveau)
        nouveau = re.sub(r"« ", "« ", nouveau)
        if nouveau != texte:
            noeud.replace_with(NavigableString(nouveau))


def nature_section(titre: str) -> str:
    if re.search(r"partie$", titre, re.I):
        return "partie"
    if re.match(r"Chapitre \d+", titre):
        return "chapitre"
    if titre.startswith("Que lire quand"):
        return "annexe"
    return "piece"


def texte_seul(element) -> str:
    return element.get_text(" ", strip=True)


def transformer(corps: str) -> tuple[BeautifulSoup, list[dict]]:
    soup = BeautifulSoup(corps, "html.parser")
    entrees_sommaire = []
    for section in soup.find_all("section", class_="level1", recursive=False):
        h1 = section.find("h1")
        nature = nature_section(texte_seul(h1))
        section["class"] = section.get("class", []) + [nature]
        sous_section = section.find("section", class_="level2")
        h2 = sous_section.find("h2") if sous_section else None

        if nature in ("partie", "chapitre", "piece") and h2 is not None:
            # étiquette et titre réunis dans un en-tête d'ouverture
            ouverture = soup.new_tag("header", attrs={"class": "ouverture"})
            h1.insert_before(ouverture)
            ouverture.append(h1.extract())
            ouverture.append(h2.extract())
            titre_courant = texte_seul(h2) if nature == "chapitre" else texte_seul(h1)
        else:
            ouverture = soup.new_tag("header", attrs={"class": "ouverture"})
            h1.insert_before(ouverture)
            ouverture.append(h1.extract())
            titre_courant = texte_seul(h1)

        if nature != "partie":
            marque = soup.new_tag("div", attrs={"class": "marque-courant"})
            marque.string = titre_courant
            ouverture.insert_after(marque)

        for p in section.find_all("p"):
            if p.get_text(strip=True) == "⁂":
                p["class"] = ["asterisme"]

        if nature == "partie":
            for p in section.find_all("p"):
                ems = p.find_all("em", recursive=False)
                balises = [c for c in p.contents if getattr(c, "name", None) not in (None, "br")]
                if ems and len(ems) == len(balises):
                    bloc = soup.new_tag("blockquote", attrs={"class": "epigraphe"})
                    for i, em in enumerate(ems):
                        ligne = soup.new_tag("p", attrs={"class": "reference" if i == len(ems) - 1 and len(ems) > 1 else "citation"})
                        ligne.extend(list(em.contents))
                        bloc.append(ligne)
                    p.replace_with(bloc)

        if nature == "chapitre":
            # voix de l'ado : paragraphes entre le titre et le premier astérisme
            for p in section.find_all("p"):
                if "asterisme" in p.get("class", []):
                    break
                p["class"] = p.get("class", []) + ["voix"]
            premieres_voix = section.find_all("p", class_="voix")
            if premieres_voix:
                premieres_voix[0]["class"].append("voix-debut")
                premieres_voix[-1]["class"].append("voix-fin")

        if nature in ("piece", "annexe"):
            premier = ouverture.find_next_sibling()
            while premier is not None and premier.name != "p":
                premier = premier.find("p") if premier.name == "section" else premier.find_next_sibling()
            if premier is not None and premier.find("em") and texte_seul(premier) == texte_seul(premier.find("em")):
                premier["class"] = premier.get("class", []) + ["chapeau"]

        if nature == "annexe":
            for p in section.find_all("p"):
                if p.contents and getattr(p.contents[0], "name", None) == "strong":
                    p["class"] = p.get("class", []) + ["situation"]

        entree = {"id": section["id"], "nature": nature, "etiquette": texte_seul(h1),
                  "titre": texte_seul(h2) if h2 is not None and nature != "annexe" else ""}
        entrees_sommaire.append(entree)
    return soup, entrees_sommaire


# ---------------------------------------------------------------- pages liminaires

def pages_liminaires(entrees: list[dict]) -> str:
    lignes = []
    for e in entrees:
        lien = f"#{e['id']}"
        if e["nature"] == "partie":
            lignes.append(
                f'<li class="som-partie"><a href="{lien}"><span class="som-etiquette">{e["etiquette"]}</span>'
                f'<span class="som-titre">{e["titre"]}</span></a></li>')
        elif e["nature"] == "chapitre":
            numero = e["etiquette"].replace("Chapitre ", "")
            lignes.append(
                f'<li class="som-chapitre"><a href="{lien}"><span class="som-numero">{numero}</span>'
                f'<span class="som-titre">{e["titre"]}</span></a></li>')
        else:
            lignes.append(
                f'<li class="som-piece"><a href="{lien}"><span class="som-titre">{e["etiquette"]}</span></a></li>')
    mentions = "".join(f"<p>{m}</p>" for m in MENTIONS)
    return f"""
<section class="liminaire faux-titre"><p class="ft-titre">{TITRE}</p></section>
<section class="liminaire page-titre">
  <p class="pt-auteur">{AUTEUR.upper()}</p>
  <h1 class="pt-titre">{TITRE}</h1>
  <p class="pt-sous-titre">{SOUS_TITRE}</p>
  <div class="pt-frise"></div>
</section>
<section class="liminaire mentions">{mentions}</section>
<section class="liminaire sommaire" id="sommaire">
  <h1 class="som-entete">Sommaire</h1>
  <ol>{''.join(lignes)}</ol>
</section>
"""


# ---------------------------------------------------------------- rendu

def rendre_interieur(polices: FontConfiguration) -> None:
    fichiers = fichiers_manuscrit()
    corriges = [f.name for f in fichiers if f.stem.endswith("-corrige")]
    print(f"{len(fichiers)} fichiers, dont {len(corriges)} corrigés")
    soup, entrees = transformer(markdown_vers_html(fichiers))
    document = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>{TITRE}</title>
<meta name="author" content="{AUTEUR}"></head>
<body>{pages_liminaires(entrees)}<main>{soup}</main></body></html>"""
    complet = BeautifulSoup(document, "html.parser")
    espaces_insecables(complet)
    document = str(complet)
    feuilles = [CSS(string=css_polices(), font_config=polices),
                CSS(filename=str(CHARTE_CSS), font_config=polices)]
    rendu = None
    for _ in range(3):
        rendu = HTML(string=document, base_url=str(EDITION / "charte")).render(
            stylesheets=feuilles, font_config=polices)
        courtes = fins_trop_courtes(rendu, entrees)
        if not courtes:
            break
        # une fin de chapitre de quelques lignes seules : on resserre légèrement ce chapitre
        complet = BeautifulSoup(document, "html.parser")
        for ident in courtes:
            section = complet.find(id=ident)
            classes = section.get("class", [])
            section["class"] = classes + (["serre-2"] if "serre" in classes else ["serre"])
            print(f"resserré : {ident}")
        document = str(complet)
    (EDITION / "fabrication" / "interieur.html").write_text(document, encoding="utf-8")
    rendu.write_pdf(INTERIEUR_PDF)


LIGNES_MINIMUM_FIN = 8


def lignes_du_texte(page) -> int:
    def compter(boite):
        if isinstance(boite, boxes.MarginBox):
            return 0
        if isinstance(boite, boxes.LineBox):
            return 1
        return sum(compter(enfant) for enfant in getattr(boite, "children", []))
    return compter(page._page_box)


def fins_trop_courtes(rendu, entrees: list[dict]) -> list[str]:
    debuts = {}
    for numero, page in enumerate(rendu.pages):
        for ancre in page.anchors:
            debuts.setdefault(ancre, numero)
    courtes = []
    ordre = [e for e in entrees]
    for e, suivante in zip(ordre, ordre[1:] + [None]):
        if e["nature"] == "partie":
            continue
        fin = (debuts[suivante["id"]] if suivante else len(rendu.pages)) - 1
        while fin > debuts[e["id"]] and lignes_du_texte(rendu.pages[fin]) == 0:
            fin -= 1
        if fin > debuts[e["id"]] and lignes_du_texte(rendu.pages[fin]) < LIGNES_MINIMUM_FIN:
            courtes.append(e["id"])
    return courtes


def rendre_plat(nom: str, polices: FontConfiguration) -> Path:
    source = COUVERTURE / f"{nom}.html"
    cible = COUVERTURE / f"{nom}.pdf"
    HTML(filename=str(source), base_url=str(COUVERTURE)).write_pdf(
        cible, stylesheets=[CSS(string=css_polices(), font_config=polices)], font_config=polices)
    return cible


def assembler(plat1: Path, plat4: Path, cible: Path) -> int:
    # on part de l'intérieur pour garder ses destinations nommées (liens du sommaire) et ses signets
    with pikepdf.open(plat1) as p1, pikepdf.open(INTERIEUR_PDF) as livre, pikepdf.open(plat4) as p4:
        nb_interieur = len(livre.pages)
        # l'intérieur se termine sur une page de gauche, comme un cahier relié
        if nb_interieur % 2:
            boite = livre.pages[0].mediabox
            livre.add_blank_page(page_size=(float(boite[2]), float(boite[3])))
            nb_interieur += 1
        livre.pages.insert(0, p1.pages[0])
        livre.pages.append(p4.pages[0])
        livre.Root.PageLabels = pikepdf.Dictionary(Nums=pikepdf.Array([
            0, pikepdf.Dictionary(P=pikepdf.String("Couverture")),
            1, pikepdf.Dictionary(S=pikepdf.Name.D, St=1),
            nb_interieur + 1, pikepdf.Dictionary(P=pikepdf.String("Quatrième de couverture")),
        ]))
        livre.Root.PageLayout = pikepdf.Name.SinglePage
        with livre.open_metadata() as meta:
            meta["dc:title"] = TITRE
            meta["dc:creator"] = [AUTEUR]
            meta["dc:description"] = SOUS_TITRE
            meta["dc:language"] = ["fr"]
        livre.docinfo["/Title"] = TITRE
        livre.docinfo["/Author"] = AUTEUR
        livre.docinfo["/Subject"] = SOUS_TITRE
        cible.parent.mkdir(exist_ok=True)
        livre.save(cible)
        return len(livre.pages)


def main() -> None:
    arguments = argparse.ArgumentParser(description="Compose le PDF de lecture.")
    arguments.add_argument("--piste", choices=sorted(PISTES), default="a",
                           help="piste de couverture (a par défaut)")
    piste = arguments.parse_args().piste
    nom_plat1, nom_plat4, cible = PISTES[piste]
    if not shutil.which("pandoc"):
        sys.exit("pandoc introuvable")
    preparer_polices()
    polices = FontConfiguration()
    rendre_interieur(polices)
    plat1 = rendre_plat(nom_plat1, polices)
    plat4 = rendre_plat(nom_plat4, polices)
    total = assembler(plat1, plat4, cible)
    print(f"{cible.relative_to(EDITION)} : {total} pages")


if __name__ == "__main__":
    main()
