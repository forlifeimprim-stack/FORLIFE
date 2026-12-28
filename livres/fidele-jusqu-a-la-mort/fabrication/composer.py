"""Compose le livre « Fidèle jusqu’à la mort » : intérieur A5, livre avec couverture, et Word.

Usage (depuis le dossier du livre) : NODE_PATH=$(npm root -g) python3 fabrication/composer.py
Sorties : sortie/fidele-jusqu-a-la-mort-interieur.pdf (pour l’imprimeur),
          sortie/fidele-jusqu-a-la-mort.pdf (avec la 1re et la 4e de couverture), .docx

Chaque élément du livre est imprimé à part, ce qui permet de l’ouvrir en belle page (page de droite),
de calculer le sommaire paginé, puis d’ajouter folios et titres courants.
"""
import html, io, json, re, shutil, subprocess, tempfile
from pathlib import Path

from pypdf import PdfReader, PdfWriter

ICI = Path(__file__).resolve().parent
LIVRE = ICI.parent
POLICES = ICI / "polices"
SORTIE = LIVRE / "sortie"
NOM = "fidele-jusqu-a-la-mort"
TITRE = "Fidèle jusqu’à la mort"
SOUS_TITRE = "Ce que le Roi des rois attend de toi"
AUTEUR = "Kouadio Koffi Elisée"

# Palette propre à ce livre : violet royal et cuivre
VIOLET, CUIVRE, ENCRE, GRIS = "#432360", "#ad5a2b", "#232028", "#5b5266"

CSS = f"""
@font-face {{ font-family: Cinzel; font-weight: 700; src: url('{POLICES}/cinzel-700.woff2'); }}
@font-face {{ font-family: Fraunces; font-weight: 600; src: url('{POLICES}/fraunces-600.ttf'); }}
@font-face {{ font-family: Fraunces; font-weight: 800; src: url('{POLICES}/fraunces-800.ttf'); }}
@font-face {{ font-family: Fraunces; font-weight: 400; font-style: italic; src: url('{POLICES}/fraunces-400-italique.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 400; src: url('{POLICES}/garamond-400.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 400; font-style: italic; src: url('{POLICES}/garamond-400-italique.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 600; src: url('{POLICES}/garamond-600.ttf'); }}
@font-face {{ font-family: Garamond; font-weight: 600; font-style: italic; src: url('{POLICES}/garamond-600-italique.ttf'); }}
@page {{ size: 148mm 210mm; margin: 20mm 17mm 21mm 17mm; }}
html {{ -webkit-print-color-adjust: exact; }}
body {{ font-family: Garamond, serif; font-size: 11.6pt; line-height: 1.5; color: {ENCRE};
        text-align: justify; hyphens: auto; margin: 0; }}
p {{ margin: 0; text-indent: 5mm; orphans: 2; widows: 2; }}
.c-titre + p, h3 + p, blockquote + p, .chap + p, .sans p, .footnotes p {{ text-indent: 0; }}
.partie {{ text-align: center; padding-top: 58mm; }}
.p-label {{ font-family: Garamond; font-weight: 600; color: {CUIVRE}; font-size: 12pt; letter-spacing: 0.22em; text-transform: uppercase; }}
.p-label::after {{ content: ""; display: block; width: 14mm; border-top: 0.35mm solid {CUIVRE}; margin: 7mm auto 0; }}
.p-titre {{ font-family: Fraunces; font-weight: 600; color: {VIOLET}; font-size: 25pt; line-height: 1.18; margin-top: 7mm; hyphens: none; text-wrap: balance; }}
.chap {{ text-align: center; margin: 22mm 0 10mm 0; hyphens: none; }}
.c-label {{ font-family: Garamond; font-weight: 600; color: {CUIVRE}; font-size: 11pt; letter-spacing: 0.22em; text-transform: uppercase; }}
.c-titre {{ font-family: Fraunces; font-weight: 600; color: {VIOLET}; font-size: 20pt; line-height: 1.2; margin-top: 4mm; text-wrap: balance; }}
blockquote {{ margin: 4mm 7mm 4.5mm 7mm; padding: 0; text-align: center; font-style: italic; color: {VIOLET}; font-size: 11pt; line-height: 1.45; break-inside: avoid; hyphens: none; }}
blockquote p {{ text-indent: 0; text-align: center; text-wrap: pretty; }}
blockquote .ref {{ font-style: normal; font-size: 9.2pt; color: {CUIVRE}; }}
.chap + blockquote {{ margin: 0 7mm 9mm 7mm; }}
h3 {{ font-family: Fraunces, serif; font-weight: 600; font-size: 12.5pt; line-height: 1.3; color: {CUIVRE};
      margin: 1.5em 0 0.55em 0; break-after: avoid; text-align: left; hyphens: none; }}
.priere {{ margin: 1.5em 0 1em 8mm; text-align: left; hyphens: none; color: {VIOLET}; }}
.priere p {{ text-indent: 0; margin-bottom: 0.8em; break-inside: avoid; }}
.bord {{ line-height: 1.46; }}
.bord .chap {{ margin-top: 10mm; }}
.depeche p {{ margin-bottom: 0.45em; }}
.depeche .chap {{ margin-top: 12mm; padding-bottom: 6mm; border-bottom: 0.3mm solid {CUIVRE}; }}
.depeche .c-titre {{ font-size: 17pt; font-weight: 400; font-style: italic; }}
.sans p {{ margin-bottom: 0.7em; }}
strong {{ font-weight: 600; }}
sup {{ font-size: 0.7em; line-height: 0; color: {CUIVRE}; }}
a {{ color: inherit; text-decoration: none; }}
.footnotes {{ font-size: 9pt; line-height: 1.35; color: {GRIS}; margin-top: 6mm; break-inside: avoid; }}
.footnotes hr {{ border: 0; border-top: 0.3mm solid {CUIVRE}; width: 25mm; margin: 0 0 3mm 0; }}
.footnotes ol {{ padding-left: 5mm; margin: 0; }}
.footnote-back {{ display: none; }}
.faux {{ padding-top: 52mm; text-align: center; font-family: Cinzel; font-weight: 700; text-transform: uppercase; font-size: 14pt; color: {VIOLET}; }}
.titre {{ text-align: center; padding-top: 14mm; hyphens: none; }}
.titre .aut {{ font-weight: 600; font-size: 12pt; letter-spacing: 0.22em; text-transform: uppercase; color: {GRIS}; }}
.titre .grand {{ font-family: Cinzel; font-weight: 700; text-transform: uppercase; font-size: 32pt; line-height: 1.2; color: {VIOLET}; margin: 34mm 0 8mm 0; }}
.titre .filet {{ width: 18mm; border-top: 0.4mm solid {CUIVRE}; margin: 0 auto 7mm; }}
.titre .ss {{ font-family: Fraunces; font-style: italic; color: {CUIVRE}; font-size: 13pt; }}
.mentions {{ padding-top: 108mm; font-size: 8.8pt; line-height: 1.45; color: {GRIS}; text-align: left; hyphens: none; }}
.mentions p {{ text-indent: 0; margin-bottom: 1.6mm; }}
.dedicace {{ padding-top: 52mm; text-align: center; font-style: italic; font-size: 13pt; line-height: 1.6; color: {VIOLET}; }}
.dedicace p, .exergue p {{ text-indent: 0; text-align: center; margin-bottom: 5mm; }}
.dedicace b {{ font-style: normal; font-weight: 600; letter-spacing: 0.06em; }}
.exergue {{ padding: 60mm 8mm 0; text-align: center; font-family: Fraunces; font-style: italic; font-size: 14pt; line-height: 1.45; color: {VIOLET}; hyphens: none; }}
.exergue .src {{ display: block; font-family: Garamond; font-weight: 600; font-style: normal; font-size: 9.5pt; letter-spacing: 0.18em; text-transform: uppercase; color: {CUIVRE}; margin-top: 5mm; }}
.sommaire .chap {{ margin: 6mm 0 7mm; }}
.sommaire ul {{ list-style: none; padding: 0; margin: 0; hyphens: none; }}
.sommaire li {{ display: flex; align-items: baseline; margin: 0 0 1.1mm 0; font-size: 10.6pt; line-height: 1.3; text-align: left; break-inside: avoid; }}
.sommaire li .n {{ flex: 0 0 8mm; color: {CUIVRE}; font-weight: 600; }}
.sommaire li .t {{ flex: 0 1 auto; }}
.sommaire li .pts {{ flex: 1 1 6mm; border-bottom: 0.25mm dotted #b9afc2; margin: 0 2mm; min-width: 6mm; }}
.sommaire li .f {{ flex: 0 0 auto; }}
.sommaire li.s-partie {{ font-family: Fraunces; font-weight: 600; color: {VIOLET}; margin-top: 3.6mm; font-size: 10.2pt; break-after: avoid; }}
"""


def decoupe(t):
    a, _, b = t.partition(" — ")
    return a.strip(), b.strip()


def bloc_titre(label, titre):
    lab = f'<div class="c-label">{html.escape(label)}</div>' if titre else ""
    return f'<div class="chap">{lab}<div class="c-titre">{html.escape(titre or label)}</div></div>'


def pandoc(md):
    h = subprocess.run(["pandoc", "-f", "markdown", "-t", "html5"], input=md,
                       capture_output=True, text=True, check=True).stdout
    # référence biblique sous les citations détachées
    h = re.sub(r"(<br />\s*)(\([^()<]+\))(?=</p>\s*</blockquote>)", r'\1<span class="ref">\2</span>', h)
    # prières : suites de paragraphes entièrement en italique avec retours à la ligne
    vers = r"<p>(?:<em>(?:(?!</?p>).)*?</em>(?:<br />\s*)?)+</p>"
    return re.sub(rf"(?:{vers}\s*)+", lambda m: f'<div class="priere">{m.group(0)}</div>\n'
                  if "<br" in m.group(0) else m.group(0), h, flags=re.S)


def elements():
    """Découpe les manuscrits en éléments : partie, dépêche, chapitre, introduction, conclusion."""
    for f in sorted((LIVRE / "manuscrit").glob("*.md")):
        for m in re.finditer(r"^(#{1,2}) (.+)\n((?:(?!#{1,2} ).*\n?)*)", f.read_text(encoding="utf-8"), re.M):
            label, titre = decoupe(m.group(2))
            corps = m.group(3).strip()
            bas = label.lower()
            genre = ("partie" if bas.endswith("partie") else "depeche" if "dépêche" in bas
                     else "chapitre" if bas.startswith("chapitre") else "bord")
            yield dict(genre=genre, label=label, titre=titre, md=corps)


def liminaire(nom):
    t = (LIVRE / "liminaires" / f"{nom}.md").read_text(encoding="utf-8")
    m = re.match(r"# ([^\n]+)\n(.*)", t, re.S)
    return decoupe(m.group(1)), m.group(2).strip()


def page_html(corps, css=""):
    return (f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{TITRE}</title>'
            f"<style>{CSS}{css}</style></head><body>{corps}</body></html>")


def imprime(tmp, pages):
    """pages = {nom: html} ; renvoie {nom: PdfReader}."""
    travaux = []
    for nom, h in pages.items():
        (tmp / f"{nom}.html").write_text(h, encoding="utf-8")
        travaux.append([(tmp / f"{nom}.html").as_uri(), str(tmp / f"{nom}.pdf")])
    (tmp / "travaux.json").write_text(json.dumps(travaux))
    subprocess.run(["node", str(ICI / "imprimer.js"), str(tmp / "travaux.json")], check=True)
    return {n: PdfReader(str(tmp / f"{n}.pdf")) for n in pages}


FAUX = f'<section class="faux">{TITRE}</section>'
PAGE_TITRE = (f'<section class="titre"><div class="aut">{AUTEUR}</div>'
              f'<div class="grand">Fidèle<br>jusqu’à<br>la mort</div><div class="filet"></div>'
              f'<div class="ss">{SOUS_TITRE}</div></section>')
MENTIONS = f"""<section class="mentions"><p><b>{TITRE}</b><br>{SOUS_TITRE}</p>
<p>© {AUTEUR}, 2026.<br>Tous droits réservés. Aucune partie de ce livre ne peut être reproduite sans l’autorisation écrite de l’auteur, sauf pour de courtes citations accompagnées de leur source.</p>
<p>Les citations bibliques sont tirées de la Bible Louis Segond (1910).</p>
<p>Photos de couverture\u00a0: Freepik.</p>
<p>ISBN\u00a0: à venir.<br>Dépôt légal\u00a0: à venir.</p></section>"""
DEDICACE = '<section class="dedicace"><p>À mon père,<br><b>KOUADIO KOUAKOU SAMUEL</b>,</p><p>fidèle au Seigneur en tout.</p></section>'
EXERGUE = ('<section class="exergue"><p>«\u00a0Sois fidèle jusqu’à la mort, et je te donnerai la couronne de vie.\u00a0»'
           '<span class="src">Apocalypse 2.10</span></p></section>')


def sommaire_html(entrees):
    li = []
    for e in entrees:
        if e["genre"] == "partie":
            li.append(f'<li class="s-partie"><span class="t">{html.escape(e["label"])} · {html.escape(e["titre"])}</span></li>')
            continue
        num = re.sub(r"\D", "", e["label"]) if e["genre"] == "chapitre" else ""
        if e["genre"] == "chapitre":
            t = e["titre"]
        elif e["genre"] == "depeche":
            t = f'{e["label"]}\u00a0: {e["titre"]}'
        else:
            t = f'{e["label"]}\u00a0: {e["titre"]}' if e["titre"] else e["label"]
        t = f"<i>{html.escape(t)}</i>" if e["genre"] == "depeche" else html.escape(t)
        li.append(f'<li><span class="n">{num}</span><span class="t">{t}</span><span class="pts"></span>'
                  f'<span class="f">{e.get("page", "000")}</span></li>')
    return page_html(f'<section class="sommaire">{bloc_titre("Sommaire", "")}<ul>{"".join(li)}</ul></section>')


def interieur(tmp):
    elts = list(elements())
    (rl, rt), rmd = liminaire("remerciements")
    (al, at), amd = liminaire("avant-propos")
    remerc = dict(genre="bord", label=rl, titre=rt, nom="remerciements")
    avant = dict(genre="bord", label=al, titre=at, nom="avant-propos")
    pages = {"faux": page_html(FAUX), "titre": page_html(PAGE_TITRE), "mentions": page_html(MENTIONS),
             "dedicace": page_html(DEDICACE), "exergue": page_html(EXERGUE),
             "remerciements": page_html(f'<div class="sans">{bloc_titre(rl, rt)}{pandoc(rmd)}</div>'),
             "avant-propos": page_html(bloc_titre(al, at) + pandoc(amd))}
    for i, e in enumerate(elts):
        e["nom"] = f"e{i:02d}"
        if e["genre"] == "partie":
            h = f'<div class="partie"><div class="p-label">{e["label"]}</div><div class="p-titre">{e["titre"]}</div></div>'
        else:
            h = f'<div class="{e["genre"]}">{bloc_titre(e["label"], e["titre"])}{pandoc(e["md"])}</div>'
        pages[e["nom"]] = page_html(h)
    entrees = [remerc, avant] + elts
    pages["sommaire"] = sommaire_html(entrees)
    pdf = imprime(tmp, pages)

    # Ordre du livre : (nom, début en page de droite ?, titre courant)
    ordre = [("faux", True, None), ("titre", True, None), ("mentions", False, None), ("dedicace", True, None),
             ("exergue", True, None), ("remerciements", True, rl), ("avant-propos", True, al), ("sommaire", True, "Sommaire")]
    for e in elts:
        droite = e["genre"] in ("partie", "depeche", "bord")
        ordre.append((e["nom"], droite, None if e["genre"] == "partie" else (e["titre"] or e["label"])))
    plan, debut = [], {}   # plan : (nom, index de page) ou None pour une page blanche
    for nom, droite, _ in ordre:
        if droite and len(plan) % 2:
            plan.append(None)
        debut[nom] = len(plan) + 1
        plan += [(nom, k) for k in range(len(pdf[nom].pages))]
    while len(plan) % 4:
        plan.append(None)
    for e in entrees:
        e["page"] = debut[e["nom"]]
    nb = len(pdf["sommaire"].pages)
    pdf["sommaire"] = imprime(tmp, {"sommaire": sommaire_html(entrees)})["sommaire"]
    assert len(pdf["sommaire"].pages) == nb

    # Folios et titres courants
    courant = {n: c for n, _, c in ordre}
    muets = {"faux", "titre", "mentions", "dedicace", "exergue"} | {e["nom"] for e in elts if e["genre"] == "partie"}
    deco = []
    for i, p in enumerate(plan, 1):
        c = ""
        if p and p[0] not in muets:
            c = f'<div class="fo">{i}</div>'
            if p[1] > 0:
                txt = TITRE if i % 2 == 0 else courant[p[0]]
                c += f'<div class="tc">{html.escape(txt)}</div>'
        deco.append(f'<div class="pg">{c}</div>')
    css = f"""@page {{ margin: 0; }} .pg {{ position: relative; width: 148mm; height: 209.9mm; break-after: page; overflow: hidden; hyphens: none; }}
.pg:last-child {{ break-after: auto; }}
.fo {{ position: absolute; bottom: 10mm; left: 0; right: 0; text-align: center; font-size: 9.5pt; color: {CUIVRE}; }}
.tc {{ position: absolute; top: 10mm; left: 0; right: 0; text-align: center; font-style: italic; font-size: 9pt; color: {GRIS}; }}"""
    calque = imprime(tmp, {"calque": page_html("".join(deco), css)})["calque"]
    assert len(calque.pages) == len(plan), (len(calque.pages), len(plan))

    w = PdfWriter()
    for i, p in enumerate(plan):
        if p is None:
            w.add_blank_page(*[float(x) for x in calque.pages[0].mediabox[2:]])
        else:
            w.add_page(pdf[p[0]].pages[p[1]])
            if p[0] not in muets:
                w.pages[i].merge_page(calque.pages[i])
    parent = None
    for e in entrees:
        nom = " · ".join(x for x in (e["label"], e["titre"]) if x)
        if e["genre"] == "partie":
            parent = w.add_outline_item(nom, e["page"] - 1)
        else:
            w.add_outline_item(nom, e["page"] - 1, parent=None if e["genre"] == "bord" else parent)
    w.add_metadata({"/Title": TITRE, "/Author": AUTEUR, "/Subject": SOUS_TITRE})
    w.compress_identical_objects()
    out = SORTIE / f"{NOM}-interieur.pdf"
    w.write(str(out))
    print(out.name, len(plan), "pages ;", {e["label"]: e["page"] for e in entrees if e["genre"] != "depeche"})
    return out, entrees


def avec_couverture(inter):
    couv = LIVRE / "couverture"
    if not (couv / "plat1.pdf").exists():
        return
    w = PdfWriter()
    w.append(str(couv / "plat1.pdf"), import_outline=False)
    w.append(str(inter))
    w.append(str(couv / "plat4.pdf"), import_outline=False)
    w.add_metadata({"/Title": TITRE, "/Author": AUTEUR, "/Subject": SOUS_TITRE})
    w.write(str(SORTIE / f"{NOM}.pdf"))
    print(f"{NOM}.pdf", len(w.pages), "pages avec la couverture")


# ---------------------------------------------------------------- Word
SAUT = '\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n'


def reference_docx(chemin):
    """Modèle Word aux couleurs du livre (A5, violet et cuivre)."""
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
    from docx.oxml.ns import qn
    from docx.shared import Mm, Pt, RGBColor
    chemin.write_bytes(subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"], capture_output=True, check=True).stdout)
    d = Document(str(chemin))
    s = d.sections[0]
    s.page_width, s.page_height = Mm(148), Mm(210)
    s.left_margin = s.right_margin = Mm(17); s.top_margin = Mm(20); s.bottom_margin = Mm(20)
    rgb = lambda h: RGBColor.from_string(h[1:].upper())

    par_nom = {st.name.lower(): st for st in d.styles}

    def style(nom, police="Garamond", taille=None, coul=None, gras=None, ital=None, al=None, avant=None, apres=None):
        st = par_nom[nom.lower()]; f = st.font
        rpr = st.element.get_or_add_rPr(); rf = rpr.get_or_add_rFonts()
        for a in list(rf.attrib):
            del rf.attrib[a]
        for a in ("ascii", "hAnsi", "cs", "eastAsia"):
            rf.set(qn(f"w:{a}"), police)
        if taille: f.size = Pt(taille)
        if coul: f.color.rgb = rgb(coul)
        if gras is not None: f.bold = gras
        if ital is not None: f.italic = ital
        pf = st.paragraph_format
        if al is not None: pf.alignment = al
        if avant is not None: pf.space_before = Pt(avant)
        if apres is not None: pf.space_after = Pt(apres)
    style("Normal", taille=11.5, coul=ENCRE)
    style("Body Text", taille=11.5, coul=ENCRE, al=AL.JUSTIFY, avant=0, apres=6)
    style("First Paragraph", taille=11.5, coul=ENCRE, al=AL.JUSTIFY, avant=0, apres=6)
    style("Block Text", taille=11, coul=VIOLET, ital=True, al=AL.CENTER, avant=6, apres=8)
    style("Title", "Georgia", 30, VIOLET, True, al=AL.CENTER, avant=130, apres=12)
    style("Subtitle", "Georgia", 13, CUIVRE, False, True, AL.CENTER, apres=12)
    style("Author", taille=12, coul=GRIS, al=AL.CENTER)
    style("Heading 1", "Georgia", 22, VIOLET, True, al=AL.CENTER, avant=90, apres=18)
    style("Heading 2", "Georgia", 17, VIOLET, True, al=AL.CENTER, avant=36, apres=16)
    style("Heading 3", "Georgia", 12.5, CUIVRE, True, avant=14, apres=5)
    style("Footnote Text", taille=9, coul=GRIS)
    for h in ("Heading 1", "Heading 2"):
        par_nom[h.lower()].paragraph_format.page_break_before = True
    d.save(str(chemin))


def word(tmp, entrees):
    from xml.sax.saxutils import escape
    ref = tmp / "ref.docx"; reference_docx(ref)
    (rl, rt), rmd = liminaire("remerciements"); (al, _), amd = liminaire("avant-propos")
    lignes = [" · ".join(x for x in (e["label"], e["titre"]) if x) for e in entrees]
    p = lambda contenu: f"<w:p><w:pPr><w:spacing w:after=\"40\"/></w:pPr>{contenu}</w:p>"
    r = lambda t: f'<w:r><w:t xml:space="preserve">{escape(t)}</w:t></w:r>'
    ouvre = ('<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> TOC \\o "1-2" \\h \\z \\u </w:instrText></w:r>'
             '<w:r><w:fldChar w:fldCharType="separate"/></w:r>')
    toc = "".join(p((ouvre if i == 0 else "") + r(t) + ('<w:r><w:fldChar w:fldCharType="end"/></w:r>' if i == len(lignes) - 1 else ""))
                  for i, t in enumerate(lignes))
    centre = lambda t: f'\n::: {{custom-style="Block Text"}}\n{t}\n:::\n'
    debut = (f'---\ntitle: "{TITRE}"\nsubtitle: "{SOUS_TITRE}"\nauthor: "{AUTEUR}"\nlang: fr\n---\n{SAUT}\n'
             f"© {AUTEUR}, 2026. Tous droits réservés.\n\nLes citations bibliques sont tirées de la Bible Louis Segond (1910).\n\n"
             f"Photos de couverture\u00a0: Freepik.\n\nISBN\u00a0: à venir. Dépôt légal\u00a0: à venir.\n{SAUT}"
             + centre("À mon père,\\\nKOUADIO KOUAKOU SAMUEL,\\\nfidèle au Seigneur en tout.") + SAUT
             + centre("«\u00a0Sois fidèle jusqu’à la mort, et je te donnerai la couronne de vie.\u00a0»\\\n(Apocalypse 2.10)")
             + f"\n# {rl} — {rt}\n\n{rmd}\n\n# {al}\n\n{amd}\n{SAUT}"
             + f'\n::: {{custom-style="Subtitle"}}\nSommaire\n:::\n\n```{{=openxml}}\n{toc}\n```\n\n')
    (tmp / "debut.md").write_text(debut, encoding="utf-8")
    # une dépêche ou un chapitre qui suit un titre de partie garde son saut de page
    corps = [str(f) for f in sorted((LIVRE / "manuscrit").glob("*.md"))]
    out = SORTIE / f"{NOM}.docx"
    subprocess.run(["pandoc", "-f", "markdown", "--file-scope", str(tmp / "debut.md"), *corps,
                    f"--reference-doc={ref}", "-o", str(out)], check=True)
    # folios centrés, champ sommaire à rafraîchir à l’ouverture
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
    from docx.oxml import OxmlElement, parse_xml
    from docx.oxml.ns import qn, nsdecls
    d = Document(str(out))
    s = d.sections[0]; s.different_first_page_header_footer = True
    pf = s.footer.paragraphs[0]; pf.alignment = AL.CENTER
    pf._p.append(parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr=" PAGE "><w:r><w:t>1</w:t></w:r></w:fldSimple>'))
    u = OxmlElement("w:updateFields"); u.set(qn("w:val"), "true"); d.settings.element.append(u)
    d.save(str(out))
    print(out.name)


if __name__ == "__main__":
    SORTIE.mkdir(exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    inter, entrees = interieur(tmp)
    avec_couverture(inter)
    word(tmp, entrees)
    shutil.rmtree(tmp)
