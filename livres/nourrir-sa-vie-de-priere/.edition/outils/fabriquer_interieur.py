"""Compose l'intérieur du livre en PDF (14 x 21 cm) : pages liminaires, sommaire, corps reconstitué.
Usage : python3 fabriquer_interieur.py  (lance d'abord reconstituer.py)"""
import pathlib, re, subprocess, sys
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration

EDITION = pathlib.Path(__file__).resolve().parent.parent
LIVRE = EDITION.parent
subprocess.run([sys.executable, str(EDITION / "outils/reconstituer.py")], check=True, stdout=subprocess.DEVNULL)
corps = (EDITION / "manuscrit/livre-corps.html").read_text()
POLICES = EDITION / "charte/polices/ttf"
FLAMME = (EDITION / "charte/flamme.svg").as_uri()
N = " "

# Sommaire : à partir de l'introduction, parties en intertitres, chapitres et annexes avec leurs pages.
entrees = re.findall(r'<section class="(chapitre|partie|liminaire)" id="([^"]+)">\s*<h1[^>]*>(?:<span class="etiquette">(.*?)</span>)?<span class="titre">(.*?)</span></h1>', corps)
lignes_sommaire = []
actif = False
for classe, ident, etiquette, titre in entrees:
    if etiquette == "Introduction":
        actif = True
    if not actif:
        continue
    if classe == "partie":
        lignes_sommaire.append(f'<li class="toc-partie"><span class="toc-etiquette">{etiquette}</span><span class="toc-titre">{titre}</span></li>')
    else:
        lignes_sommaire.append(f'<li class="toc-chapitre"><a href="#{ident}"><span class="toc-etiquette">{etiquette}</span><span class="toc-titre">{titre}</span></a></li>')
sommaire = '<section class="sommaire" id="sommaire"><h1 class="liminaire"><span class="titre">Sommaire</span></h1><ul class="toc">' + "".join(lignes_sommaire) + "</ul></section>"
# Lettrine en HTML : le ::first-letter flottant de WeasyPrint se place une ligne trop bas.
corps = re.sub(r'(<section class="(?:chapitre|liminaire)" id="(?!dedicace)[^"]+">\s*<h1.*?</h1>\s*(?:<h[23]>.*?</h[23]>\s*)?<p)>(\w)',
               r'\1 class="ouvre"><span class="lettrine">\2</span>', corps)
# Une phrase qui annonce un verset ne doit pas rester seule en bas de page.
corps = re.sub(r'<p>((?:(?!</p>).)*?)</p>\n<blockquote>', r'<p class="annonce">\1</p>\n<blockquote>', corps, flags=re.S)
corps = re.sub(r'\[À VÉRIFIER[^\]]*\]', lambda m: f'<span class="a-completer">{m.group(0)}</span>', corps)
corps = corps.replace('<section class="chapitre" id="introduction">', sommaire + '\n<section class="chapitre" id="introduction">', 1)

A_COMPLETER = lambda t: f'<span class="a-completer">[À COMPLÉTER PAR L’AUTEUR{N}: {t}]</span>'
liminaires = f"""
<section class="faux-titre"><p>Nourrir sa vie de prière</p></section>
<section class="page-titre">
  <p class="pt-auteur">Kouadio Koffi Elisée</p>
  <h1 class="pt-titre">Nourrir sa vie<br>de prière</h1>
  <p class="pt-filet"></p>
  <p class="pt-sous-titre">De la prière comme discipline<br>à la prière comme mode de vie</p>
  <p class="pt-accroche">Apprendre à prier, grandir dans la communion avec Dieu et développer une vie spirituelle profonde, stable et persévérante.</p>
  <p class="pt-editeur">Forlife Com</p>
</section>
<section class="mentions">
  <p>© 2026 Kouadio Koffi Elisée. Tous droits réservés.</p>
  <p>Sauf mention contraire, les citations bibliques sont tirées de la Bible Louis Segond 1910.</p>
  <p>Conception de la couverture et mise en page{N}: Forlife Com, Bingerville.<br>Image de couverture créée avec un outil d’intelligence artificielle générative.</p>
  <p>Éditeur{N}: {A_COMPLETER("nom et adresse de l’éditeur")}</p>
  <p>ISBN{N}: {A_COMPLETER("numéro ISBN")}</p>
  <p>Dépôt légal{N}: {A_COMPLETER("numéro et date")}</p>
  <p>Achevé d’imprimer{N}: {A_COMPLETER("imprimeur, lieu et date d’impression")}</p>
</section>
"""
document = f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Nourrir sa vie de prière</title></head><body>{liminaires}{corps}</body></html>'


def face(famille, fichier, poids, style="normal"):
    return f"@font-face {{ font-family: '{famille}'; src: url('{(POLICES / fichier).as_uri()}'); font-weight: {poids}; font-style: {style}; }}\n"


css = "".join([
    face("Garamond", "eb-garamond-latin-400-normal.ttf", 400), face("Garamond", "eb-garamond-latin-400-italic.ttf", 400, "italic"),
    face("Garamond", "eb-garamond-latin-500-normal.ttf", 500), face("Garamond", "eb-garamond-latin-600-normal.ttf", 600),
    face("Garamond", "eb-garamond-latin-700-normal.ttf", 700), face("Garamond", "eb-garamond-latin-600-italic.ttf", 600, "italic"),
    face("Playfair", "playfair-display-latin-700-normal.ttf", 700), face("Playfair", "playfair-display-latin-800-normal.ttf", 800),
    face("Playfair", "playfair-display-latin-900-normal.ttf", 900), face("Playfair", "playfair-display-latin-500-italic.ttf", 500, "italic"),
    face("Playfair", "playfair-display-latin-600-normal.ttf", 600),
]) + f"""
@page {{ size: 140mm 210mm; margin: 19mm 15mm 19mm 20mm;
  @top-center {{ font-family: 'Garamond'; font-style: italic; font-size: 8.6pt; color: #555; vertical-align: bottom; padding-bottom: 5mm; }}
  @top-left {{ font-family: 'Playfair'; font-weight: 600; font-size: 8.4pt; color: #222; vertical-align: bottom; padding-bottom: 5mm; }}
  @top-right {{ font-family: 'Playfair'; font-weight: 600; font-size: 8.4pt; color: #222; vertical-align: bottom; padding-bottom: 5mm; }}
}}
@page :left {{ margin-left: 15mm; margin-right: 20mm; @top-left {{ content: counter(page); }} @top-center {{ content: "Nourrir sa vie de prière"; }} }}
@page :right {{ @top-right {{ content: counter(page); }} @top-center {{ content: string(courant); }} }}
@page :blank {{ @top-left {{ content: none; }} @top-center {{ content: none; }} @top-right {{ content: none; }} }}
@page muette {{ @top-left {{ content: none; }} @top-center {{ content: none; }} @top-right {{ content: none; }} }}
@page :nth(1 of ouverture) {{ @top-left {{ content: none; }} @top-center {{ content: none; }} @top-right {{ content: none; }}
  @bottom-center {{ content: counter(page); font-family: 'Playfair'; font-weight: 600; font-size: 8.4pt; color: #222; vertical-align: top; padding-top: 6mm; }} }}

html {{ font-family: 'Garamond'; font-size: 10.9pt; line-height: 1.36; color: #111; hyphens: auto; hyphenate-limit-chars: 6 3 3; }}
body {{ margin: 0; }}
p {{ margin: 0; text-align: justify; text-indent: 1.15em; orphans: 2; widows: 2; }}
h1, h2, h3, h4 {{ hyphens: manual; text-align: left; break-after: avoid; }}
h1 + p, h2 + p, h3 + p, h4 + p, .encadre-libelle + p, .encadre-titre + p, blockquote + p, ul + p, table + p, figure + p {{ text-indent: 0; }}

/* Pages liminaires */
.faux-titre, .page-titre, .mentions {{ page: muette; }}
.faux-titre {{ break-after: page; padding-top: 52mm; text-align: center; }}
.faux-titre p {{ font-family: 'Playfair'; font-weight: 700; font-size: 15pt; text-indent: 0; text-align: center; letter-spacing: .02em; }}
.page-titre {{ break-before: right; break-after: page; text-align: center; height: 170mm; position: relative; }}
.page-titre p {{ text-indent: 0; text-align: center; hyphens: manual; }}
.pt-auteur {{ font-family: 'Playfair'; font-weight: 700; font-size: 10.5pt; letter-spacing: .2em; text-transform: uppercase; margin-top: 14mm !important; }}
.pt-titre {{ font-family: 'Playfair'; font-weight: 900; font-size: 30pt; line-height: 1.05; text-align: center; margin: 16mm 0 0; text-transform: uppercase; }}
.pt-filet {{ width: 7mm; height: 10mm; margin: 7mm auto 6mm !important; background: url('{FLAMME}') no-repeat center / contain; }}
.pt-sous-titre {{ font-family: 'Playfair'; font-style: italic; font-weight: 500; font-size: 12.5pt; line-height: 1.3; }}
.pt-accroche {{ font-size: 10pt; font-style: italic; color: #444; margin: 12mm 8mm 0 !important; line-height: 1.4; }}
.pt-editeur {{ position: absolute; bottom: 0; left: 0; right: 0; font-family: 'Playfair'; font-weight: 700; font-size: 10pt; letter-spacing: .12em; text-transform: uppercase; }}
.mentions {{ break-after: page; padding-top: 112mm; font-size: 8.2pt; line-height: 1.45; color: #333; }}
.mentions p {{ text-indent: 0; text-align: left; margin-bottom: 1.6mm; hyphens: manual; }}
.a-completer {{ background: #e6e6e6; padding: 0 .6mm; }}

/* Ouvertures */
section.liminaire, section.chapitre, section.partie, section.sommaire {{ break-before: right; }}
section.chapitre, section.partie, section.liminaire, section.sommaire {{ page: ouverture; }}
h1 .titre {{ string-set: courant content(text); }}
h1.liminaire {{ font-family: 'Playfair'; font-weight: 700; font-size: 19pt; text-align: center; margin: 22mm 0 11mm; }}
h1.liminaire::after, h1.chapitre::after, h1.partie::after {{ content: ""; display: block; width: 5mm; height: 7mm; margin: 5mm auto 0; background: url('{FLAMME}') no-repeat center / contain; }}
h1.chapitre {{ text-align: center; margin: 17mm 0 11mm; }}
h1 .etiquette {{ display: block; font-family: 'Playfair'; font-weight: 700; font-size: 8.6pt; letter-spacing: .32em; text-transform: uppercase; color: #555; margin-bottom: 4mm; }}
h1.chapitre .titre {{ display: block; font-family: 'Playfair'; font-weight: 700; font-size: 20pt; line-height: 1.15; text-align: center; }}
h1.partie {{ text-align: center; margin: 24mm 0 10mm; }}
h1.partie .etiquette {{ font-size: 10pt; margin-bottom: 6mm; }}
h1.partie .titre {{ display: block; font-family: 'Playfair'; font-weight: 900; font-size: 23pt; line-height: 1.12; text-transform: uppercase; letter-spacing: .01em; }}
section.partie > p {{ font-size: 10.6pt; }}
.lettrine {{ float: left; font-family: 'Playfair'; font-weight: 700; font-size: 46pt; line-height: 38pt; height: 40pt; margin: 1.2pt 1.6mm 0 -.6pt; padding: 0; }}
p.ouvre {{ text-indent: 0; }}
#dedicace p {{ font-style: italic; text-indent: 0; text-align: center; margin: 0 6mm 3.2mm; }}

/* Intertitres */
h2 {{ font-family: 'Playfair'; font-weight: 700; font-size: 12.4pt; line-height: 1.22; margin: 7.5mm 0 3mm; }}
h3 {{ font-family: 'Playfair'; font-style: italic; font-weight: 500; font-size: 11.2pt; line-height: 1.25; margin: 5.5mm 0 2mm; }}
h4 {{ font-family: 'Garamond'; font-weight: 600; font-size: 8.4pt; letter-spacing: .16em; text-transform: uppercase; color: #333; margin: 4mm 0 1.5mm; }}
.biblio {{ text-indent: -5mm; padding-left: 5mm; text-align: left; margin-top: 2.4mm; }}
.annonce {{ break-after: avoid; }}
.biblio + p:not(.biblio) {{ text-indent: 0; margin-top: 2.4mm; }}
.reference {{ text-indent: 0; margin: 1mm 0 1.5mm; font-style: italic; }}
.reference .libelle {{ font-style: normal; font-weight: 600; }}

/* Citations bibliques */
blockquote {{ margin: 3mm 0 3.2mm 5mm; padding-left: 4mm; border-left: .5pt solid #8a8a8a; font-size: 10.2pt; line-height: 1.34; font-style: italic; color: #1d1d1d; }}
blockquote p {{ text-indent: 0; text-align: left; hyphens: manual; }}

/* Listes */
ul {{ margin: 2mm 0 2.6mm; padding: 0; list-style: none; }}
li {{ padding-left: 5mm; text-indent: -3.4mm; text-align: left; margin-bottom: .9mm; }}
li::before {{ content: "•"; display: inline-block; width: 3.4mm; text-indent: 0; color: #555; }}

/* Encadrés */
.encadre, .priere {{ break-inside: avoid; }}
.encadre {{ margin: 6mm 0 5mm; padding: 4.2mm 5mm 3.6mm; }}
.mediter {{ background: #eeeeee; }}
.exercice, .fiche {{ border: .6pt solid #1a1a1a; }}
.fiche {{ padding: 3.6mm 4.5mm 3mm; }}
.fiche li, .fiche p {{ font-size: 8.8pt; line-height: 1.22; margin-bottom: .45mm; }}
.fiche ul {{ margin: .6mm 0 1.4mm; }}
.encadre-libelle {{ font-family: 'Playfair'; font-weight: 700; font-size: 8.4pt; letter-spacing: .26em; text-transform: uppercase; text-indent: 0; text-align: left; margin-bottom: 2.4mm; break-after: avoid; }}
.encadre-libelle::before {{ content: ""; display: inline-block; width: 2.6mm; height: 3.6mm; margin-right: 2mm; vertical-align: -.4mm; background: url('{FLAMME}') no-repeat center / contain; }}
.encadre-titre {{ font-family: 'Playfair'; font-style: italic; font-weight: 500; font-size: 11.4pt; text-indent: 0; text-align: left; margin: -1mm 0 2.6mm; break-after: avoid; }}
.encadre p, .encadre li {{ font-size: 10.3pt; }}
.encadre ul {{ margin: 1mm 0; }}
.priere {{ margin: 7mm 4mm 6mm; padding: 0; font-style: italic; }}
.priere .encadre-libelle {{ font-family: 'Playfair'; font-weight: 700; font-style: normal; font-size: 8.4pt; letter-spacing: .3em; text-transform: uppercase; text-align: center; margin-bottom: 3.4mm; }}
.priere .encadre-libelle::before {{ display: block; width: 4mm; height: 5.6mm; margin: 0 auto 2mm; }}
.priere .encadre-titre {{ text-align: center; font-size: 12pt; }}
.priere p {{ text-indent: 0; margin-bottom: 1.8mm; text-align: left; hyphens: manual; }}
.journal {{ margin: 5mm 0; break-inside: avoid; }}
.journal .encadre-libelle {{ text-align: left; }}
.journal p {{ text-indent: 0; margin-top: 2.6mm; }}
.ligne-ecriture {{ height: 7mm; border-bottom: .4pt solid #888; margin: 0 !important; }}
.champ {{ display: flex; }}
.champ span {{ white-space: nowrap; margin-right: 2mm; }}
.champ::after {{ content: ""; flex: 1; border-bottom: .4pt solid #888; }}

/* Tableaux et plan */
table {{ width: 100%; border-collapse: collapse; margin: 4mm 0 4.5mm; font-size: 8.6pt; line-height: 1.28; break-inside: avoid; }}
th {{ font-family: 'Playfair'; font-weight: 700; font-size: 7.8pt; text-align: left; border-bottom: .8pt solid #111; padding: 1.4mm 1.4mm; }}
td {{ border-bottom: .3pt solid #b5b5b5; padding: 1.3mm 1.4mm; vertical-align: top; text-align: left; hyphens: manual; }}
tr.total td {{ font-weight: 600; border-bottom: .8pt solid #111; }}
table.paliers td:not(:first-child), table.paliers th:not(:first-child) {{ text-align: center; white-space: nowrap; }}
table.parcours td:last-child {{ white-space: nowrap; }}
figure.plan {{ margin: 5mm 0 5mm; break-inside: avoid; }}
figure.plan svg {{ width: 105mm; height: 57.7mm; }}
figure.plan figcaption {{ font-style: italic; font-size: 9.4pt; text-align: center; margin: 1.5mm 0 2mm; }}
ol.legende {{ columns: 2; column-gap: 5mm; font-size: 8.6pt; line-height: 1.3; margin: 0; padding-left: 4.5mm; }}
ol.legende li {{ padding-left: 0; text-indent: 0; margin: 0 0 .5mm; }}
ol.legende li::before {{ content: none; }}

/* Sommaire */
.toc {{ list-style: none; margin: 0; padding: 0; }}
.toc li {{ padding: 0; text-indent: 0; margin: 0; break-inside: avoid; }}
.toc-partie {{ break-after: avoid; }}
.toc li::before {{ content: none; }}
.toc a {{ color: inherit; text-decoration: none; }}
.toc-partie {{ margin: 5mm 0 1.8mm !important; padding-top: 2.2mm !important; border-top: .4pt solid #999; }}
.toc-partie .toc-etiquette {{ display: block; font-family: 'Playfair'; font-weight: 700; font-size: 7pt; letter-spacing: .24em; text-transform: uppercase; color: #666; }}
.toc-partie .toc-etiquette:empty {{ display: none; }}
.toc-partie .toc-titre {{ display: block; font-family: 'Playfair'; font-weight: 700; font-size: 10.6pt; line-height: 1.25; }}
.toc-chapitre {{ font-size: 10.2pt; margin: 0 0 1.5mm !important; }}
.toc-chapitre a {{ display: block; }}
.toc-chapitre .toc-etiquette:empty {{ display: none; }}
.toc-chapitre .toc-etiquette {{ display: block; font-family: 'Playfair'; font-weight: 700; font-size: 6.8pt; letter-spacing: .2em; text-transform: uppercase; color: #666; }}
.toc-chapitre a::after {{ content: leader('.') target-counter(attr(href url), page); }}
"""

config = FontConfiguration()
sortie = LIVRE / "sortie" / "interieur-nourrir-sa-vie-de-priere.pdf"
doc = HTML(string=document, base_url=str(EDITION)).render(stylesheets=[CSS(string=css, font_config=config)], font_config=config)
if len(doc.pages) % 2:
    document = document.replace("</body>", '<section class="page-finale"></section></body>')
    css += ".page-finale {{ page: muette; break-before: page; }}".replace("{{", "{").replace("}}", "}")
    doc = HTML(string=document, base_url=str(EDITION)).render(stylesheets=[CSS(string=css, font_config=config)], font_config=config)
doc.write_pdf(sortie)
print(sortie, len(doc.pages), "pages")
