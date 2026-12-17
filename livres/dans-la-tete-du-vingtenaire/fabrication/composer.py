"""Compose le PDF de lecture de « Dans la tête du vingtenaire ».

Usage : python3 fabrication/composer.py   (depuis le dossier du livre)
Sortie : sortie/dans-la-tete-du-vingtenaire-lecture.pdf
Charte reprise de « Le cœur des ados » : Fraunces + EB Garamond, crème, bordeaux, ocre.
"""
import glob, os, re, subprocess, html
from pathlib import Path

ICI = Path(__file__).resolve().parent
LIVRE = ICI.parent
MANUSCRIT = sorted(glob.glob(str(LIVRE / "manuscrit" / "*.md")))
POLICES = ICI / "polices"

PARTIES = ("Première partie", "Deuxième partie", "Troisième partie", "Quatrième partie")


def fragment(md_path):
    out = subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", md_path],
                         capture_output=True, text=True, check=True).stdout
    # Marquer les pages de partie
    for p in PARTIES:
        out = out.replace(f">{p}</h1>", f' class="partie">{p}</h1>')
    out = out.replace("<p>⁂</p>", '<p class="etoile">⁂</p>')
    return out


def sommaire():
    lignes = []
    for f in MANUSCRIT:
        txt = Path(f).read_text(encoding="utf-8")
        h1s = re.findall(r"^# (.+)$", txt, re.M)
        h2s = re.findall(r"^## (.+)$", txt, re.M)
        for h1, h2 in zip(h1s, h2s):
            if h1 in PARTIES:
                lignes.append(f'<li class="s-partie">{html.escape(h1)} · {html.escape(h2)}</li>')
            elif h1.startswith("Chapitre"):
                lignes.append(f'<li><span>{html.escape(h1)}</span> {html.escape(h2)}</li>')
            else:
                lignes.append(f'<li><span>{html.escape(h1)}</span> {html.escape(h2) if h2 != h1 else ""}</li>')
        if not h2s:
            for h1 in h1s:
                lignes.append(f'<li><span>{html.escape(h1)}</span></li>')
    return "\n".join(lignes)


CSS = f"""
@font-face {{ font-family: Fraunces; font-weight: 600; src: url('{POLICES}/fraunces-600.ttf'); }}
@font-face {{ font-family: Fraunces; font-weight: 800; src: url('{POLICES}/fraunces-800.ttf'); }}
@font-face {{ font-family: Fraunces; font-style: italic; src: url('{POLICES}/fraunces-400-italique.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 400; src: url('{POLICES}/garamond-400.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 400; font-style: italic; src: url('{POLICES}/garamond-400-italique.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 600; src: url('{POLICES}/garamond-600.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 600; font-style: italic; src: url('{POLICES}/garamond-600-italique.ttf'); }}
@page {{ size: 148mm 210mm; margin: 18mm 16mm 20mm 16mm; }}
html {{ background: #ffffff; }}
body {{ font-family: Garamond, serif; font-size: 11.6pt; line-height: 1.5; color: #2b2320;
        text-align: justify; hyphens: auto; margin: 0; }}
p {{ margin: 0 0 0.55em 0; orphans: 2; widows: 2; }}
h1 {{ font-family: Fraunces, serif; font-weight: 800; color: #7a1f2b; font-size: 13pt;
      letter-spacing: 0.12em; text-transform: uppercase; text-align: center;
      break-before: page; margin: 34mm 0 4mm 0; }}
h1 + h2 {{ font-family: Fraunces, serif; font-weight: 600; font-size: 21pt; line-height: 1.15;
      color: #2b2320; text-align: center; margin: 0 0 14mm 0; text-transform: none; letter-spacing: 0; }}
h1.partie {{ margin-top: 62mm; color: #b07a1f; }}
h1.partie + h2 {{ font-size: 25pt; color: #7a1f2b; margin-bottom: 10mm; }}
h1.partie + h2 + p, h1.partie + h2 + p + p {{ text-align: center; font-style: italic; color: #5a4a40; margin: 0 8mm; }}
h3 {{ font-family: Fraunces, serif; font-weight: 600; font-size: 12.5pt; color: #7a1f2b;
      margin: 1.3em 0 0.5em 0; break-after: avoid; text-align: left; }}
p.etoile {{ text-align: center; color: #b07a1f; font-size: 15pt; margin: 0.9em 0; }}
em {{ font-style: italic; }}
strong {{ font-weight: 600; color: #7a1f2b; }}
.titre {{ break-after: page; text-align: center; padding-top: 38mm; }}
.titre .sur {{ font-family: Fraunces; font-style: italic; color: #b07a1f; font-size: 13pt; }}
.titre .grand {{ font-family: Fraunces; font-weight: 800; font-size: 30pt; line-height: 1.1; color: #7a1f2b; margin: 6mm 0; }}
.titre .auteur {{ font-family: Garamond; font-size: 13pt; letter-spacing: 0.15em; text-transform: uppercase; margin-top: 22mm; }}
.titre .mention {{ font-style: italic; color: #5a4a40; margin-top: 22mm; font-size: 10pt; }}
.sommaire h1 {{ break-before: avoid; margin-top: 10mm; }}
.sommaire ul {{ list-style: none; padding: 0; margin: 0; }}
.sommaire li {{ margin: 0 0 1.6mm 0; text-align: left; font-size: 10.8pt; }}
.sommaire li span {{ font-family: Fraunces; font-weight: 600; color: #7a1f2b; font-size: 9.5pt; margin-right: 2mm; }}
.sommaire li.s-partie {{ font-family: Fraunces; font-weight: 600; color: #b07a1f; margin-top: 4mm; }}
"""


def main():
    corps = "\n".join(fragment(f) for f in MANUSCRIT)
    page = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">
<title>Dans la tête du vingtenaire</title><style>{CSS}</style></head><body>
<section class="titre"><div class="sur">Pour toi qui as entre vingt et trente ans</div>
<div class="grand">Dans la tête<br>du vingtenaire</div>
<div class="sur">Un refuge et un miroir quand tout va mal</div>
<div class="auteur">Kouadio Koffi Elisée</div>
<div class="mention">Version de lecture · premier jet · décembre 2026</div></section>
<section class="sommaire"><h1>Sommaire</h1><ul>{sommaire()}</ul></section>
{corps}</body></html>"""
    sortie = LIVRE / "sortie"
    sortie.mkdir(exist_ok=True)
    html_path = ICI / "interieur.html"
    html_path.write_text(page, encoding="utf-8")
    pdf = sortie / "dans-la-tete-du-vingtenaire-lecture.pdf"
    subprocess.run(["node", str(ICI / "imprimer.js"), html_path.as_uri(), str(pdf)], check=True)
    print("PDF :", sortie / "dans-la-tete-du-vingtenaire-lecture.pdf")


if __name__ == "__main__":
    main()
