"""Couverture complète (plat 4 + dos + plat 1) en PDF avec 3 mm de fonds perdus.
Usage : python3 couverture.py <pages> [epaisseur_feuille_mm]
Dos = pages / 2 x épaisseur d'une feuille (offset 80 g, main 1,25 : 0,10 mm). À remplacer par la valeur de l'imprimeur."""
import pathlib, subprocess, sys
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration

EDITION = pathlib.Path(__file__).resolve().parent.parent
LIVRE = EDITION.parent
pages = int(sys.argv[1]) if len(sys.argv) > 1 else 352
feuille = float(sys.argv[2]) if len(sys.argv) > 2 else 0.10
DOS = round(pages / 2 * feuille, 1)
PLAT, HAUT, FP = 140, 210, 3
LARGEUR = 2 * PLAT + DOS

subprocess.run([sys.executable, str(EDITION / "outils/fond_couverture.py"),
                str(EDITION / "images/couverture-chemin-ia-apercu.jpg"), str(DOS),
                str(EDITION / "couverture/fond-couverture.jpg")], check=True, stdout=subprocess.DEVNULL)

POLICES = EDITION / "charte/polices/ttf"
def face(famille, fichier, poids, style="normal"):
    return f"@font-face {{ font-family: '{famille}'; src: url('{(POLICES / fichier).as_uri()}'); font-weight: {poids}; font-style: {style}; }}\n"

css_polices = "".join([
    face("Cinzel", "cinzel-latin-400-normal.ttf", 400), face("Cinzel", "cinzel-latin-600-normal.ttf", 600),
    face("Cinzel", "cinzel-latin-700-normal.ttf", 700), face("Cinzel", "cinzel-latin-800-normal.ttf", 800),
    face("Cormorant", "cormorant-garamond-latin-500-normal.ttf", 500),
    face("Cormorant", "cormorant-garamond-latin-500-italic.ttf", 500, "italic"),
    face("Cormorant", "cormorant-garamond-latin-600-italic.ttf", 600, "italic"),
    face("Garamond", "eb-garamond-latin-400-normal.ttf", 400), face("Garamond", "eb-garamond-latin-400-italic.ttf", 400, "italic"),
    face("Garamond", "eb-garamond-latin-500-normal.ttf", 500), face("Garamond", "eb-garamond-latin-600-normal.ttf", 600),
    face("Poppins", "poppins-latin-600-normal.ttf", 600),
    face("Playfair", "playfair-display-latin-700-normal.ttf", 700), face("Playfair", "playfair-display-latin-800-normal.ttf", 800),
    face("Playfair", "playfair-display-latin-900-normal.ttf", 900), face("Playfair", "playfair-display-latin-500-italic.ttf", 500, "italic"),
])

OR = "#E2B867"
OR_PALE = "#F5E9D0"
ORANGE = "#EA7822"
MARQUE = (f'<svg viewBox="28 52 164 186" xmlns="http://www.w3.org/2000/svg"><g fill="{ORANGE}">'
          '<circle cx="59.24" cy="209.06" r="25.45"/>'
          '<path d="m59.23,55.5h112.07c9.44,0,17.09,7.650,17.09,17.09h0c0,16.06-13.02,29.08-29.08,29.08H47.23c-9.44,0-17.09-7.64-17.1-17.08h0c0-16.06,13.02-29.08,29.08-29.08Z"/>'
          '<path d="m56.23,121.44h62.72c7.290,0,13.2,5.91,13.2,13.2v8.65c0,12.41-10.06,22.47-22.47,22.47h-62.69c-7.29,0-13.2-5.91-13.2-13.2v-8.65c0-12.4,10.04-22.45,22.44-22.47Z"/>'
          '</g></svg>')

N = " "  # espace fine insécable
html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Nourrir sa vie de prière, couverture</title></head><body>
<div class="fond"></div>

<section class="plat4">
  <p class="titre-p4">Nourrir<br><span>sa vie de prière</span></p>
  <p class="accroche">Tu sais que la prière compte.</p>
  <p class="intro">Tu as peut-être pris de bonnes résolutions, puis les occupations ont repris le dessus, et ta prière est devenue rare ou réservée aux jours difficiles. Tu n’es pas seul dans ce cas.</p>
  <h2 class="rubrique">À propos du livre</h2>
  <p>Ce livre t’invite à vivre la prière comme une relation avec Dieu, jour après jour. En onze chapitres, tu poses des fondements solides, tu apprends à bâtir une discipline aimante avec l’aide du Saint-Esprit et de la Parole, puis tu entres dans l’intercession, la prière d’autorité et l’écoute de Dieu.</p>
  <p>Le cas pratique «{N}Une heure dans le tabernacle{N}» te guide étape par étape, du parvis jusqu’au lieu très saint, pour un temps de prière d’au moins une heure. Le parcours de 30 jours, en annexe, t’aide à faire de ces pages une habitude.</p>
  <div class="chiffres">
    <div><b>11</b><span>chapitres pour bâtir<br>une vie de prière</span></div>
    <div><b>1</b><span>heure guidée<br>dans le tabernacle</span></div>
    <div><b>30</b><span>jours de prière<br>et de méditation</span></div>
  </div>
  <p class="citation">Un matin, Jésus s’est levé «{N}pendant qu’il faisait encore très sombre{N}» pour aller prier. Ce livre t’aide à prendre, toi aussi, le chemin de Sa présence.</p>
  <h2 class="rubrique">À propos de l’auteur</h2>
  <div class="auteur">
    <div class="photo"><span>Photo<br>de l’auteur<br><small>à fournir</small></span></div>
    <p><b>Kouadio Koffi Elisée</b> est moniteur d’école du dimanche à l’église CMA, entrepreneur et co-fondateur de <span class="nom">Forlife Com</span>, agence de communication intégrée à Bingerville (imprimerie et services de communication pour entreprises, solutions digitales, studio photo). Il est marié à Mme Kouadio, née <span class="nom">Koffi Assena Grâce</span>.</p>
  </div>
  <div class="pied">
    <div class="editeur">{MARQUE}<div><b>Forlife Com</b><small>Bingerville, Côte d’Ivoire</small></div></div>
    <div class="ean"><span>ISBN<br>et code-barres EAN-13<br><small>à compléter</small></span></div>
  </div>
</section>

<div class="dos">
  <div class="dos-texte"><span class="dos-auteur">Kouadio Koffi Elisée</span><span class="dos-titre">Nourrir sa vie de prière</span></div>
  <div class="dos-marque">{MARQUE}</div>
</div>

<section class="plat1">
  <p class="auteur-face">Kouadio Koffi Elisée</p>
  <h1><span class="l1">Nourrir</span><span class="l2">sa vie de</span><span class="l3">Prière</span></h1>
  <p class="sous-titre">De la prière comme discipline à la prière comme mode de vie</p>
</section>
</body></html>"""

css = css_polices + f"""
@page {{ size: {LARGEUR}mm {HAUT}mm; bleed: {FP}mm; margin: 0; }}
html, body {{ margin: 0; padding: 0; }}
body {{ font-family: 'Garamond'; color: #fff; }}
.fond {{ position: absolute; left: -{FP}mm; top: -{FP}mm; width: {LARGEUR + 2*FP}mm; height: {HAUT + 2*FP}mm;
  background: url('{(EDITION / "couverture/fond-couverture.jpg").as_uri()}') no-repeat; background-size: 100% 100%; }}

/* Plat 4 */
.plat4 {{ position: absolute; left: 13mm; top: 12mm; width: {PLAT - 26}mm; height: {HAUT - 23}mm; }}
.plat4 p {{ font-size: 10.2pt; line-height: 1.34; margin: 0 0 2mm; text-align: justify; hyphens: auto; color: #F3EEE4; }}
.titre-p4 {{ font-family: 'Playfair'; font-weight: 800; font-size: 17pt !important; line-height: 1 !important; text-align: center !important;
  text-transform: uppercase; letter-spacing: .04em; color: #fff !important; margin-bottom: 5mm !important; }}
.titre-p4 span {{ font-size: 10.5pt; font-weight: 700; letter-spacing: .12em; }}
.accroche {{ font-family: 'Playfair'; font-style: italic; font-weight: 500; font-size: 17pt !important; line-height: 1.15 !important;
  color: {OR} !important; text-align: left !important; margin-bottom: 1.5mm !important; }}
.intro {{ font-style: italic; }}
.rubrique {{ font-family: 'Playfair'; font-weight: 700; font-size: 10pt; letter-spacing: .1em; text-transform: uppercase; color: #fff;
  margin: 4.5mm 0 2.2mm; line-height: 1; }}
.chiffres {{ display: flex; justify-content: space-between; margin: 3.5mm 0 3.5mm; padding: 2.6mm 0;
  border-top: .25mm solid rgba(226,184,103,.6); border-bottom: .25mm solid rgba(226,184,103,.6); }}
.chiffres div {{ display: flex; align-items: center; width: 33%; }}
.chiffres b {{ font-family: 'Playfair'; font-weight: 800; font-variant-numeric: lining-nums; font-size: 21pt; color: {OR}; margin-right: 2mm; line-height: 1; }}
.chiffres span {{ font-size: 8pt; line-height: 1.15; color: #EDE6D8; }}
.citation {{ font-style: italic; font-size: 11.2pt !important; line-height: 1.3 !important;
  text-align: center !important; color: {OR_PALE} !important; margin: 1mm 3mm 0 !important; }}
.auteur {{ display: flex; align-items: flex-start; }}
.photo {{ flex: none; width: 28mm; height: 35mm; margin-right: 4.5mm; border: .6mm solid #F3EEE4; background: rgba(255,255,255,.07);
  display: flex; align-items: center; justify-content: center; text-align: center; }}
.photo span {{ font-family: 'Playfair'; font-size: 7pt; color: {OR_PALE}; line-height: 1.4; }}
.auteur p {{ font-size: 9.8pt; line-height: 1.34; margin: 0; }}
.auteur b {{ font-weight: 600; color: #fff; }}
.nom {{ hyphens: manual; white-space: nowrap; }}
.pied {{ position: absolute; left: 0; right: 0; bottom: 0; display: flex; justify-content: space-between; align-items: flex-end; }}
.editeur {{ display: flex; align-items: center; }}
.editeur svg {{ width: 8mm; height: 9mm; margin-right: 2.2mm; }}
.editeur b {{ display: block; font-family: 'Poppins'; font-weight: 600; font-size: 10pt; color: #fff; line-height: 1.1; }}
.editeur small {{ display: block; font-size: 7pt; color: #D9D3C4; }}
.ean {{ width: 40mm; height: 24mm; background: #fff; display: flex; align-items: center; justify-content: center; text-align: center; }}
.ean span {{ font-family: 'Garamond'; font-size: 7.5pt; color: #333; line-height: 1.3; }}

/* Dos : titre lu de bas en haut (usage français) */
.dos {{ position: absolute; left: {PLAT}mm; top: 0; width: {DOS}mm; height: {HAUT}mm; }}
.dos-texte {{ position: absolute; left: {DOS/2 - HAUT/2}mm; top: {HAUT/2 - DOS/2}mm; width: {HAUT}mm; height: {DOS}mm;
  transform: rotate(-90deg); display: flex; align-items: center; justify-content: center; padding: 0 14mm 0 24mm; box-sizing: border-box; }}
.dos-auteur {{ font-family: 'Playfair'; font-weight: 700; font-size: 8pt; letter-spacing: .12em; text-transform: uppercase; color: {OR_PALE}; margin-right: 7mm; white-space: nowrap; }}
.dos-titre {{ font-family: 'Playfair'; font-weight: 800; font-size: 14pt; letter-spacing: .05em; text-transform: uppercase; color: #fff; white-space: nowrap; }}
.dos-marque {{ position: absolute; bottom: 9mm; left: {DOS/2 - 3.5}mm; width: 7mm; }}
.dos-marque svg {{ width: 7mm; height: 8mm; }}

/* Plat 1 */
.plat1 {{ position: absolute; left: {PLAT + DOS}mm; top: 0; width: {PLAT}mm; height: {HAUT}mm; text-align: center; }}
.auteur-face {{ position: absolute; top: 12mm; left: 0; right: 0; margin: 0; font-family: 'Playfair'; font-weight: 700; font-size: 12pt;
  letter-spacing: .18em; text-transform: uppercase; color: #fff; font-size: 12.5pt; }}
h1 {{ position: absolute; top: 152mm; left: 0; right: 0; margin: 0; font-family: 'Playfair'; font-weight: 900; line-height: .92;
  text-transform: uppercase; color: #fff; }}
h1 span {{ display: block; }}
.l1 {{ font-size: 46pt; letter-spacing: .01em; }}
.l2 {{ font-size: 17pt; font-weight: 700; letter-spacing: .3em; margin: 1.6mm 0 1.2mm; color: {OR_PALE}; }}
.l3 {{ font-size: 56pt; letter-spacing: .01em; }}
.sous-titre {{ position: absolute; top: 193mm; left: 12mm; right: 12mm; margin: 0; font-family: 'Playfair'; font-style: italic; font-weight: 500;
  font-size: 10.5pt; line-height: 1.2; color: {OR_PALE}; }}
"""

config = FontConfiguration()
sortie = LIVRE / "sortie" / "couverture-nourrir-sa-vie-de-priere.pdf"
HTML(string=html, base_url=str(EDITION)).write_pdf(sortie, stylesheets=[CSS(string=css, font_config=config)], font_config=config)
print(f"{sortie}  dos {DOS} mm, largeur {LARGEUR} mm + 2 x {FP} mm")
