"""Compose « Fragile, mais pas seul » : PDF 170 × 240 mm (avec couverture) et Word.

Usage (depuis le dossier du livre) : NODE_PATH=$(npm root -g) python3 fabrication/composer.py
Entrée : manuscrit/fragile-mais-pas-seul.md ; couverture : couverture/plat1.pdf et plat4.pdf
Sorties : sortie/fragile-mais-pas-seul.pdf (complet), sortie/fragile-mais-pas-seul-interieur.pdf, sortie/fragile-mais-pas-seul.docx
"""
import re, subprocess, html
from pathlib import Path

ICI = Path(__file__).resolve().parent
LIVRE = ICI.parent
MS = LIVRE / "manuscrit" / "fragile-mais-pas-seul.md"
POL = ICI / "polices"
NOM = "fragile-mais-pas-seul"
AUTEUR = "Kouadio Koffi Elisée"
NUIT, OR, ENCRE, GRIS = "#0e1526", "#c27a22", "#23211e", "#55504a"


def decoupe(t):
    a, _, b = t.partition(" — ")
    return a.strip(), b.strip()


def pretraite(md):
    lignes = md.splitlines()
    out, dans_partie = [], False
    for l in lignes:
        m = re.match(r"^# (.+)$", l)
        if m:
            if dans_partie:
                out.append("</div>\n"); dans_partie = False
            lab, tit = decoupe(m.group(1))
            if lab.startswith("Partie") or lab == "Annexes":
                out.append(f'<div class="partie"><div class="p-label">{html.escape(lab)}</div>'
                           f'<div class="p-titre">{html.escape(tit)}</div>\n')
                dans_partie = True
            else:
                out.append(f'<div class="chap"><div class="c-label">{html.escape(lab)}</div>'
                           f'<h1 class="c-titre">{html.escape(tit)}</h1></div>\n')
            continue
        out.append(l)
    if dans_partie:
        out.append("</div>")
    return "\n".join(out)


def sommaire(md):
    items = []
    for t in re.findall(r"^# (.+)$", md, re.M):
        lab, tit = decoupe(t)
        if lab.startswith("Partie") or lab == "Annexes":
            items.append(f'<li class="s-partie"><b>{html.escape(lab)}</b> · {html.escape(tit)}</li>')
        else:
            items.append(f'<li><span>{html.escape(lab)}</span>{html.escape(tit)}</li>')
    return "\n".join(items)


CSS = f"""
@font-face {{ font-family: Fraunces; font-weight: 600; src: url('{POL}/fraunces-600.ttf'); }}
@font-face {{ font-family: Fraunces; font-weight: 800; src: url('{POL}/fraunces-800.ttf'); }}
@font-face {{ font-family: Fraunces; font-style: italic; src: url('{POL}/fraunces-400-italique.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 400; src: url('{POL}/garamond-400.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 400; font-style: italic; src: url('{POL}/garamond-400-italique.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 600; src: url('{POL}/garamond-600.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 600; font-style: italic; src: url('{POL}/garamond-600-italique.ttf'); }}
@page {{ size: 170mm 240mm; margin: 21mm 21mm 26mm 21mm; }}
body {{ font-family: Garamond, serif; font-size: 11.4pt; line-height: 1.45; color: {ENCRE};
        text-align: justify; hyphens: auto; margin: 0; }}
p {{ margin: 0; text-indent: 5.5mm; orphans: 2; widows: 2; }}
.chap + p, h3 + p, blockquote + p, .priere + p, div + p, ul + p {{ text-indent: 0; }}
p + p {{ margin-top: 0.15em; }}
.chap {{ break-before: page; margin: 30mm 0 11mm 0; text-align: left; }}
.c-label {{ font-family: Fraunces; font-weight: 800; color: {OR}; font-size: 8.5pt; letter-spacing: 0.28em; text-transform: uppercase; }}
.c-titre {{ font-family: Fraunces; font-weight: 800; color: {NUIT}; font-size: 23pt; line-height: 1.12; margin: 3mm 0 0 0;
           padding-bottom: 5mm; border-bottom: 0.5mm solid {OR}; width: 85%; }}
.chap + p {{ font-style: italic; margin-bottom: 0.6em; }}
.partie {{ break-before: page; break-after: page; text-align: center; padding-top: 55mm; }}
.partie .p-label {{ font-family: Fraunces; font-weight: 800; color: {OR}; font-size: 10pt; letter-spacing: 0.35em; text-transform: uppercase; }}
.partie .p-titre {{ font-family: Fraunces; font-weight: 800; color: {NUIT}; font-size: 34pt; line-height: 1.1; margin: 6mm 0 5mm 0; }}
.partie p {{ text-indent: 0; text-align: center; font-family: Fraunces; font-style: italic; color: {GRIS}; font-size: 13pt; }}
.partie blockquote {{ margin: 16mm 14mm 0 14mm; border: 0; }}
.partie blockquote p {{ font-family: Garamond; font-size: 11.5pt; }}
.partie blockquote + blockquote {{ margin-top: 2mm; }}
.partie blockquote + blockquote p {{ font-style: normal; font-size: 8.5pt; letter-spacing: 0.2em; color: {OR}; }}
blockquote {{ margin: 0.8em 8mm; padding: 0; font-style: italic; color: #3d3934; }}
blockquote p {{ text-indent: 0; text-align: left; }}
h3 {{ font-family: Fraunces; font-weight: 800; font-size: 12pt; color: {NUIT}; margin: 1.3em 0 0.4em 0; break-after: avoid; }}
.priere {{ margin: 1.2em 6mm; padding: 4mm 2mm; border-top: 0.35mm solid {OR}; border-bottom: 0.35mm solid {OR};
          text-align: center; font-style: italic; break-inside: avoid; }}
.priere::before {{ content: "PRIÈRE"; display: block; font-family: Fraunces; font-style: normal; font-weight: 800;
          font-size: 7.5pt; letter-spacing: 0.35em; color: {OR}; margin-bottom: 2mm; }}
.priere p {{ text-indent: 0; text-align: center; }}
.signature {{ text-align: right; font-style: italic; margin: 0.9em 0 1.2em 0; break-before: avoid; }}
.signature p {{ text-indent: 0; text-align: right; }}
.ps {{ font-style: italic; margin-top: 0.8em; break-after: avoid; }}
.ps p {{ text-indent: 0; }}
ul {{ margin: 0.4em 0 0 0; padding-left: 6mm; list-style: none; }}
li {{ position: relative; margin: 0 0 0.35em 0; }}
li p {{ text-indent: 0; }}
li::before {{ content: "●"; color: {OR}; position: absolute; left: -5mm; font-size: 7pt; top: 0.35em; }}
em {{ font-style: italic; }} strong {{ font-weight: 600; }}
.page {{ break-after: page; }}
.faux {{ text-align: center; padding-top: 80mm; font-family: Fraunces; font-weight: 800; color: {NUIT}; font-size: 22pt; }}
.faux i {{ font-weight: 400; color: {OR}; font-size: 16pt; display: block; margin-top: 2mm; }}
.titre {{ text-align: center; padding-top: 38mm; }}
.titre .aut {{ font-family: Fraunces; font-weight: 600; font-size: 10pt; letter-spacing: 0.35em; text-transform: uppercase; color: {GRIS}; }}
.titre .grand {{ font-family: Fraunces; font-weight: 800; font-size: 44pt; color: {NUIT}; margin: 26mm 0 0 0; line-height: 1; }}
.titre .mais {{ font-family: Fraunces; font-style: italic; font-size: 26pt; color: {OR}; margin-top: 3mm; }}
.titre .ss {{ font-family: Garamond; font-style: italic; font-size: 13pt; color: {GRIS}; margin-top: 14mm; }}
.titre .filet {{ width: 22mm; border-top: 0.5mm solid {OR}; margin: 12mm auto 0 auto; }}
.mentions {{ padding-top: 135mm; font-size: 8.8pt; line-height: 1.5; color: {GRIS}; }}
.mentions p {{ text-indent: 0; text-align: left; margin-bottom: 0.5em; }}
.sommaire h2 {{ font-family: Fraunces; font-weight: 800; color: {NUIT}; font-size: 15pt; letter-spacing: 0.3em; text-transform: uppercase; margin: 8mm 0 8mm 0; }}
.sommaire ul {{ padding: 0; }}
.sommaire li {{ font-size: 10.6pt; margin: 0 0 1.4mm 0; text-align: left; }}
.sommaire li::before {{ content: none; }}
.sommaire li span {{ display: inline-block; width: 30mm; font-family: Fraunces; font-weight: 800; color: {OR}; font-size: 7.6pt; letter-spacing: 0.18em; text-transform: uppercase; }}
.sommaire li.s-partie {{ font-family: Fraunces; color: {NUIT}; margin-top: 4.5mm; font-size: 11pt; }}
.sommaire li.s-partie b {{ font-weight: 800; }}
"""


def main():
    md = MS.read_text(encoding="utf-8")
    corps = subprocess.run(["pandoc", "-f", "markdown-auto_identifiers", "-t", "html5"], input=pretraite(md),
                           capture_output=True, text=True, check=True).stdout
    debut = f"""
<section class="page faux">FRAGILE,<i>mais pas seul</i></section>
<section class="page"></section>
<section class="page titre"><div class="aut">{AUTEUR}</div>
<div class="grand">FRAGILE,</div><div class="mais">mais pas seul</div>
<div class="filet"></div><div class="ss">Lettres d’un moniteur<br>à toi qui te bats seul</div></section>
<section class="page mentions">
<p>© {AUTEUR}, 2026. Tous droits réservés.</p>
<p>Les citations bibliques sont tirées de la version Louis Segond (1910).</p>
<p>Les jeunes dont les histoires sont racontées dans ces lettres sont des personnages composés. Toute ressemblance avec des personnes réelles serait fortuite. Seule l’histoire de l’auteur est vraie.</p>
<p>Photos de couverture : Freepik.</p>
<p>ISBN : à venir.</p></section>
<section class="page sommaire"><h2>Sommaire</h2><ul>{sommaire(md)}</ul></section>
"""
    page = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Fragile, mais pas seul</title>
<style>{CSS}</style></head><body>{debut}{corps}</body></html>"""
    sortie = LIVRE / "sortie"; sortie.mkdir(exist_ok=True)
    h = ICI / "interieur.html"; h.write_text(page, encoding="utf-8")
    inter = sortie / f"{NOM}-interieur.pdf"
    subprocess.run(["node", str(ICI / "imprimer.js"), h.as_uri(), str(inter)], check=True)
    cv = LIVRE / "couverture"
    complet = sortie / f"{NOM}.pdf"
    subprocess.run(["pdfunite", str(cv / "plat1.pdf"), str(inter), str(cv / "plat4.pdf"), str(complet)], check=True)
    meta = ICI / "meta.yaml"
    meta.write_text(f'---\ntitle: "Fragile, mais pas seul"\nsubtitle: "Lettres d’un moniteur à toi qui te bats seul"\nauthor: "{AUTEUR}"\nlang: fr\n---\n', encoding="utf-8")
    subprocess.run(["pandoc", str(meta), str(MS), "--toc", "--toc-depth=1", "-o", str(sortie / f"{NOM}.docx")], check=True)
    print("OK", complet)


if __name__ == "__main__":
    main()
