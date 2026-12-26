"""Compose le livre « Fidèle jusqu’à la mort » : PDF A5 (lecture/impression) et Word.

Usage (depuis le dossier du livre) : NODE_PATH=$(npm root -g) python3 fabrication/composer.py
Sorties : sortie/fidele-jusqu-a-la-mort.pdf et .docx
"""
import glob, html, os, re, subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent
LIVRE = ICI.parent
# EXTRAIT=chemin.md NOM=nom : compose un seul chapitre, sans pages liminaires
EXTRAIT = os.environ.get("EXTRAIT")
MANUSCRIT = [EXTRAIT] if EXTRAIT else sorted(glob.glob(str(LIVRE / "manuscrit" / "*.md")))
POLICES = ICI / "polices"
NOM = os.environ.get("NOM", "fidele-jusqu-a-la-mort")
TITRE = "Fidèle jusqu’à la mort"
SOUS_TITRE = "Ce que le Roi des rois attend de toi"
AUTEUR = "Kouadio Koffi Elisée"


def decoupe(t):
    a, _, b = t.partition(" — ")
    return a.strip(), b.strip()


def pretraite(md):
    """Transforme les titres en blocs HTML de mise en page."""
    out = []
    for ligne in md.splitlines():
        m1 = re.match(r"^# (.+)$", ligne)
        m2 = re.match(r"^## (.+)$", ligne)
        if m1:
            label, titre = decoupe(m1.group(1))
            if "partie" in label.lower():
                out.append(f'<div class="partie"><div class="p-label">{html.escape(label)}</div>'
                           f'<div class="p-titre">{html.escape(titre)}</div></div>\n')
            else:
                out.append(f'<div class="chap"><div class="c-label">{html.escape(label)}</div>'
                           f'<div class="c-titre">{html.escape(titre)}</div></div>\n')
        elif m2:
            label, titre = decoupe(m2.group(1))
            classe = "chap depeche" if "dépêche" in label.lower() else "chap"
            out.append(f'<div class="{classe}"><div class="c-label">{html.escape(label)}</div>'
                       f'<div class="c-titre">{html.escape(titre)}</div></div>\n')
        else:
            out.append(ligne)
    return "\n".join(out)


def fragment(md_path, i):
    md = pretraite(Path(md_path).read_text(encoding="utf-8"))
    return subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", f"--id-prefix=f{i}-"],
                          input=md, capture_output=True, text=True, check=True).stdout


def sommaire():
    lignes = []
    for f in MANUSCRIT:
        for niv, t in re.findall(r"^(#{1,2}) (.+)$", Path(f).read_text(encoding="utf-8"), re.M):
            label, titre = decoupe(t)
            if "partie" in label.lower():
                lignes.append(f'<li class="s-partie">{html.escape(label)} · {html.escape(titre)}</li>')
            else:
                lignes.append(f'<li><span>{html.escape(label)}</span> {html.escape(titre)}</li>')
    return "\n".join(lignes)


VERT, OR, ENCRE = "#6b1a22", "#a8842f", "#24221f"
CSS = f"""
@font-face {{ font-family: Fraunces; font-weight: 600; src: url('{POLICES}/fraunces-600.ttf'); }}
@font-face {{ font-family: Fraunces; font-weight: 800; src: url('{POLICES}/fraunces-800.ttf'); }}
@font-face {{ font-family: Fraunces; font-style: italic; src: url('{POLICES}/fraunces-400-italique.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 400; src: url('{POLICES}/garamond-400.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 400; font-style: italic; src: url('{POLICES}/garamond-400-italique.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 600; src: url('{POLICES}/garamond-600.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 600; font-style: italic; src: url('{POLICES}/garamond-600-italique.ttf'); }}
@page {{ size: 148mm 210mm; margin: 18mm 16mm 20mm 16mm; }}
body {{ font-family: Garamond, serif; font-size: 11.6pt; line-height: 1.5; color: {ENCRE};
        text-align: justify; hyphens: auto; margin: 0; }}
p {{ margin: 0 0 0.55em 0; orphans: 2; widows: 2; }}
.partie {{ break-before: page; break-after: page; text-align: center; padding-top: 62mm; }}
.p-label {{ font-family: Fraunces; font-weight: 800; color: {OR}; font-size: 12pt; letter-spacing: 0.14em; text-transform: uppercase; }}
.p-titre {{ font-family: Fraunces; font-weight: 600; color: {VERT}; font-size: 24pt; line-height: 1.15; margin-top: 6mm; }}
.chap {{ break-before: page; text-align: center; margin: 26mm 0 10mm 0; }}
.partie + .chap {{ break-before: auto; }}
.c-label {{ font-family: Fraunces; font-weight: 800; color: {OR}; font-size: 11pt; letter-spacing: 0.14em; text-transform: uppercase; }}
.c-titre {{ font-family: Fraunces; font-weight: 600; color: {VERT}; font-size: 19pt; line-height: 1.18; margin-top: 4mm; }}
blockquote {{ margin: 3mm 6mm 4mm 6mm; padding: 0; text-align: center; font-style: italic; color: #4a4640; font-size: 10.8pt; }}
.chap + blockquote {{ margin: 0 6mm 8mm 6mm; }}
blockquote p {{ text-align: center; }}
h3 {{ font-family: Fraunces, serif; font-weight: 600; font-size: 12.5pt; color: {VERT};
      margin: 1.3em 0 0.5em 0; break-after: avoid; text-align: left; }}
em {{ font-style: italic; }}
strong {{ font-weight: 600; }}
sup {{ font-size: 0.7em; line-height: 0; }}
a {{ color: inherit; text-decoration: none; }}
.footnotes {{ font-size: 9pt; line-height: 1.35; color: #4a4640; margin-top: 4mm; break-inside: avoid; }}
.footnotes hr {{ border: 0; border-top: 0.3mm solid {OR}; width: 25mm; margin: 0 0 3mm 0; }}
.footnotes ol {{ padding-left: 5mm; margin: 0; }}
.footnotes p {{ margin: 0; }}
.footnote-back {{ display: none; }}
.titre {{ break-after: page; text-align: center; padding-top: 40mm; }}
.titre .aut {{ font-family: Garamond; font-weight: 600; font-size: 11pt; letter-spacing: 0.25em; text-transform: uppercase; color: #4a4640; }}
.titre .grand {{ font-family: Fraunces; font-weight: 800; font-size: 29pt; line-height: 1.1; color: {VERT}; margin: 16mm 0 6mm 0; }}
.titre .ss {{ font-family: Fraunces; font-style: italic; color: {OR}; font-size: 12.5pt; }}
.mentions {{ break-after: page; padding-top: 140mm; font-size: 8.5pt; line-height: 1.45; color: #4a4640; text-align: left; }}
.exergue {{ break-after: page; padding-top: 60mm; text-align: center; font-style: italic; font-size: 12pt; color: #4a4640; }}
.exergue p {{ text-align: center; margin-bottom: 10mm; }}
.exergue .src {{ display: block; font-style: normal; font-size: 9pt; letter-spacing: 0.15em; text-transform: uppercase; color: {OR}; margin-top: 2mm; }}
.sommaire h1 {{ font-family: Fraunces; font-weight: 800; color: {VERT}; font-size: 14pt; letter-spacing: 0.12em; text-transform: uppercase; text-align: center; margin: 10mm 0 8mm 0; }}
.sommaire ul {{ list-style: none; padding: 0; margin: 0; }}
.sommaire li {{ margin: 0 0 1.6mm 0; text-align: left; font-size: 10.6pt; }}
.sommaire li span {{ font-family: Fraunces; font-weight: 600; color: {OR}; font-size: 9.2pt; margin-right: 2mm; }}
.sommaire li.s-partie {{ font-family: Fraunces; font-weight: 600; color: {VERT}; margin-top: 4mm; }}
"""

DEBUT = f"""<section class="titre"><div class="aut">{AUTEUR}</div>
<div class="grand">Fidèle<br>jusqu’à<br>la mort</div><div class="ss">{SOUS_TITRE}</div></section>
<section class="mentions"><p>© {AUTEUR}, 2026. Tous droits réservés.</p>
<p>Sauf mention contraire, les citations bibliques sont tirées de la Bible Louis Segond (1910).</p>
<p>ISBN : à venir.</p></section>
<section class="exergue"><p>À mon père,<br>KOUADIO KOUAKOU SAMUEL,</p><p>fidèle au Seigneur en tout.</p></section>
<section class="exergue"><p>« Sois fidèle jusqu’à la mort, et je te donnerai la couronne de vie. »<span class="src">Apocalypse 2.10</span></p></section>
<section class="sommaire"><h1>Sommaire</h1><ul>{sommaire()}</ul></section>"""


def main():
    corps = "\n".join(fragment(f, i) for i, f in enumerate(MANUSCRIT))
    page = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{TITRE}</title>
<style>{CSS}</style></head><body>{"" if EXTRAIT else DEBUT}{corps}</body></html>"""
    sortie = LIVRE / "sortie"; sortie.mkdir(exist_ok=True)
    h = ICI / "interieur.html"; h.write_text(page, encoding="utf-8")
    pdf = sortie / f"{NOM}.pdf"
    subprocess.run(["node", str(ICI / "imprimer.js"), h.as_uri(), str(pdf)], check=True)
    meta = LIVRE / "fabrication" / "meta.yaml"
    meta.write_text(f'---\ntitle: "{TITRE}"\nsubtitle: "{SOUS_TITRE}"\nauthor: "{AUTEUR}"\nlang: fr\n---\n', encoding="utf-8")
    dedicace = [] if EXTRAIT else [str(ICI / "dedicace.md")]
    subprocess.run(["pandoc", str(meta), *dedicace, *MANUSCRIT, "--toc", "--toc-depth=2", "-o", str(sortie / f"{NOM}.docx")], check=True)
    print("OK", pdf)


if __name__ == "__main__":
    main()
